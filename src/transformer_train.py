# from json import encoder

import numpy as np
import pandas as pd
import torch
import joblib
import json

from pathlib import Path
import os

os.environ["HF_HOME"] = "D:/hf_cache"
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    EarlyStoppingCallback,
    DataCollatorWithPadding,
    set_seed,
)
from sklearn.metrics import classification_report, confusion_matrix, f1_score

from config import *
from transformer_utils import (
    load_data,
    make_validation_split,
    encode_labels,
    convert_to_dataset,
    tokenize_dataset,
    compute_metrics,
)


# --------------------------------------------------------
# Config — change this one line to swap models (Step 4/5)
# --------------------------------------------------------

# MODEL_NAME = "google/muril-base-cased"
MODEL_NAME = "ai4bharat/IndicBERTv2-MLM-only"
# MODEL_NAME = "google/muril-base-cased"
# MODEL_NAME = "ai4bharat/indic-bert"

# IMPORTANT: kept OUTSIDE the OneDrive-synced project folder.
# Training checkpoints (especially MuRIL/IndicBERT, larger than
# DistilBERT) written inside a OneDrive-synced tree risk file locks
# or corrupted saves mid-sync. Only final artifacts get copied back
# into the project folder at the end.

# All model artifacts stored on D:
MODEL_ROOT = Path("D:/Intent classification/model_output")

# Temporary checkpoints during training
OUTPUT_DIR = MODEL_ROOT / MODEL_NAME.replace("/", "_") / "checkpoints"

# Final trained model
FINAL_MODEL_DIR = MODEL_ROOT / MODEL_NAME.replace("/", "_") / "final_model"

# Misclassified samples
MISCLASSIFIED_DIR = MODEL_ROOT / MODEL_NAME.replace("/", "_")

MAX_LENGTH = 64
NUM_EPOCHS = 8
BATCH_SIZE = 16
LEARNING_RATE = 2e-5


# --------------------------------------------------------
# Main
# --------------------------------------------------------

def main():
    # Make runs reproducible
    set_seed(RANDOM_STATE)
    print("=" * 60)
    print(f"TRAINING: {MODEL_NAME}")
    
    print("=" * 60)

    # ---- Load train.csv, carve out validation (grouped, no leak) ----
    print("\nLoading train.csv...")
    full_train_df = load_data(PROCESSED_DATA.parent / "train.csv")

    train_df, val_df = make_validation_split(full_train_df)
    print(f"Train: {len(train_df)} | Val: {len(val_df)}")

    # test.csv is held out — loaded only once, at final evaluation
    test_df = load_data(PROCESSED_DATA.parent / "test.csv")

    # ---- Encode labels (fit on train only, reuse for val/test) ----
    train_df, encoder = encode_labels(train_df)
    val_df, _ = encode_labels(val_df, encoder=encoder)
    test_df, _ = encode_labels(test_df, encoder=encoder)

    num_labels = len(encoder.classes_)
    id2label = {i: label for i, label in enumerate(encoder.classes_)}
    label2id = {label: i for i, label in enumerate(encoder.classes_)}
    print(f"\nIntents ({num_labels}): {list(encoder.classes_)}")

    # ---- Convert to HF datasets ----
    train_ds = convert_to_dataset(train_df)
    val_ds = convert_to_dataset(val_df)
    test_ds = convert_to_dataset(test_df)

    # ---- Tokenize (no fixed padding here — dynamic padding via collator below) ----
    print(f"\nLoading tokenizer: {MODEL_NAME}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def _tokenize_dynamic(batch):
        return tokenizer(batch["text"], truncation=True, max_length=MAX_LENGTH)

    train_ds = train_ds.map(_tokenize_dynamic, batched=True)
    val_ds = val_ds.map(_tokenize_dynamic, batched=True)
    test_ds = test_ds.map(_tokenize_dynamic, batched=True)

    data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

    # ---- Load model, with id2label/label2id baked into config ----
    # Critical for Phase 3 (inference.py): without this, a standalone
    # loaded model has no idea which index maps to which intent name.
    print(f"Loading model: {MODEL_NAME}")
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=num_labels,
        id2label=id2label,
        label2id=label2id,
    )
    steps_per_epoch = max(1, len(train_ds) // BATCH_SIZE)
    total_steps = steps_per_epoch * NUM_EPOCHS
    warmup_steps = int(total_steps * 0.1)
    # ---- Training arguments ----
    # Small dataset (~600-650 train rows) -> real risk of overfitting fast.
    # EarlyStoppingCallback + load_best_model_at_end stop training once
    # val macro_f1 stops improving, rather than training all NUM_EPOCHS
    # regardless and hoping the best checkpoint happened to land inside them.
    training_args = TrainingArguments(
        output_dir=str(OUTPUT_DIR),
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        learning_rate=LEARNING_RATE,
        weight_decay=0.01,
        warmup_steps=warmup_steps,
        
        eval_strategy="epoch",
        save_strategy="epoch",
        save_total_limit=2,
        load_best_model_at_end=True,
        metric_for_best_model="macro_f1",
        greater_is_better=True,
        logging_dir=str(OUTPUT_DIR / "logs"),
        logging_steps=10,
        report_to="none",
        seed=RANDOM_STATE,
        dataloader_num_workers=0,  # Windows-safe: avoids multiprocessing dataloader hangs
    )
 
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_ds,
        eval_dataset=val_ds,
        compute_metrics=compute_metrics,
        processing_class=tokenizer,
        data_collator=data_collator,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=2)],
    )

    # ---- Train ----
    print("\nTraining...")
    trainer.train()

    # ---- Evaluate on validation (sanity check before touching test) ----
    print("\n" + "=" * 60)
    print("VALIDATION RESULTS")
    print("=" * 60)
    val_metrics = trainer.evaluate(val_ds)
    print(val_metrics)

    # ---- Final evaluation on held-out test.csv (only once) ----
    print("\n" + "=" * 60)
    print("FINAL TEST RESULTS")
    print("=" * 60)

    test_output = trainer.predict(test_ds)
    test_preds = np.argmax(test_output.predictions, axis=-1)
    test_labels = test_output.label_ids

    pred_intents = encoder.inverse_transform(test_preds)
    true_intents = encoder.inverse_transform(test_labels)

    print(classification_report(true_intents, pred_intents, zero_division=0))
    test_macro_f1 = f1_score(true_intents, pred_intents, average="macro", zero_division=0)
    print(f"Test Macro F1: {test_macro_f1:.4f}")

    cm = confusion_matrix(true_intents, pred_intents, labels=encoder.classes_)
    print(cm)

    # ---- Save misclassified examples (same format as svm.py / logistic_regression.py) ----
    results = test_df.copy()
    results["predicted_intent"] = pred_intents

    misclassified = results[results["intent"] != results["predicted_intent"]]
    MISCLASSIFIED_DIR.mkdir(parents=True, exist_ok=True)
    misclassified_path = MISCLASSIFIED_DIR / "misclassified.csv"
    misclassified[["text", "intent", "predicted_intent"]].to_csv(misclassified_path, index=False)
    print(f"\nMisclassified samples saved to: {misclassified_path}")
    print(misclassified[["text", "intent", "predicted_intent"]].to_string())

    # ---- Save model + tokenizer for later inference (Phase 3) ----
    # Saved to the project folder (small final artifact only, not the
    # full checkpoint history, which stays in LOCAL_CHECKPOINT_ROOT).
    # ---- Save model + tokenizer for later inference ----
    FINAL_MODEL_DIR.mkdir(parents=True, exist_ok=True)

    # Save label encoder
    joblib.dump(
        encoder,
        FINAL_MODEL_DIR / "label_encoder.pkl"
    )

    # Save training configuration
    training_config = {
        "model": MODEL_NAME,
        "epochs": NUM_EPOCHS,
        "batch_size": BATCH_SIZE,
        "learning_rate": LEARNING_RATE,
        "max_length": MAX_LENGTH,
        "num_labels": num_labels,
    }

    with open(FINAL_MODEL_DIR / "training_config.json", "w") as f:
        json.dump(training_config, f, indent=4)

    # Save model
    trainer.save_model(str(FINAL_MODEL_DIR))
    tokenizer.save_pretrained(str(FINAL_MODEL_DIR))

    print(f"\nModel saved to: {FINAL_MODEL_DIR}")


if __name__ == "__main__":
    main()
