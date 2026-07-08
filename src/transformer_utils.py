import numpy as np
import pandas as pd

from datasets import Dataset
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import StratifiedGroupKFold

from config import *


# --------------------------------------------------------
# Load Data
# --------------------------------------------------------

def load_data(path):
    """Load a CSV split (train/val/test) produced by preprocessing.py."""
    df = pd.read_csv(path)
    assert "text" in df.columns and "intent" in df.columns, \
        "Expected columns 'text' and 'intent' not found."
    return df


# --------------------------------------------------------
# Validation Split (train.csv only — never touch test.csv)
# --------------------------------------------------------

def make_validation_split(train_df, n_splits_options=(10, 9, 8, 7, 6, 5, 4), n_seed_tries=5,
                           max_missing_allowed=1, random_state=RANDOM_STATE):
    """
    Carve a validation set out of train.csv, grouped by scenario_id
    (no scenario leaks between train and val) and stratified by intent
    where possible.

    Validation only needs to give a *useful* signal for checkpoint
    selection (macro F1 trend) — it does NOT need every intent
    represented, since the actual unbiased final metric comes from
    test.csv, which already guarantees full 8-intent coverage via
    preprocessing.py's StratifiedGroupKFold. Demanding perfect val
    coverage on a small dataset just shrinks train for no correctness
    benefit, so this tolerates up to `max_missing_allowed` intents
    being thin/absent in val, and searches n_splits from largest to
    smallest (i.e. prefers the SMALLEST val / LARGEST train) first.

    test.csv must never be touched here — it stays held out until
    the very end, evaluated once.
    """
    assert "scenario_id" in train_df.columns, \
        "scenario_id missing — cannot do a grouped validation split"

    all_intents = set(train_df["intent"])
    best_result = None
    best_missing_count = float("inf")

    for n_splits in n_splits_options:
        for seed_offset in range(n_seed_tries):
            seed = random_state + seed_offset
            sgkf = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=seed)
            train_idx, val_idx = next(
                sgkf.split(train_df, y=train_df["intent"], groups=train_df["scenario_id"])
            )

            new_train_df = train_df.iloc[train_idx].reset_index(drop=True)
            val_df = train_df.iloc[val_idx].reset_index(drop=True)

            missing_intents = all_intents - set(val_df["intent"])

            if len(missing_intents) < best_missing_count:
                best_missing_count = len(missing_intents)
                best_result = (new_train_df, val_df, n_splits, seed, missing_intents)

            if len(missing_intents) <= max_missing_allowed:
                train_scenarios = set(new_train_df["scenario_id"])
                val_scenarios = set(val_df["scenario_id"])
                assert not (train_scenarios & val_scenarios), \
                    f"LEAK: scenario overlap between train and val: {train_scenarios & val_scenarios}"

                msg = f"Validation split: n_splits={n_splits}, seed={seed}, " \
                      f"train={len(new_train_df)}, val={len(val_df)}"
                if missing_intents:
                    msg += f" (val is missing/thin on: {missing_intents} — acceptable, " \
                           f"test.csv still has full coverage for the real metric)"
                print(msg)
                return new_train_df, val_df

    # Fallback: nothing hit the threshold, use the best attempt found
    new_train_df, val_df, n_splits, seed, missing_intents = best_result
    print(f"WARNING: could not get val missing-intent count <= {max_missing_allowed} "
          f"after {len(n_splits_options) * n_seed_tries} tries. "
          f"Best attempt (n_splits={n_splits}, seed={seed}): missing {missing_intents}. "
          f"Document this in your README.")

    train_scenarios = set(new_train_df["scenario_id"])
    val_scenarios = set(val_df["scenario_id"])
    assert not (train_scenarios & val_scenarios), \
        f"LEAK: scenario overlap between train and val: {train_scenarios & val_scenarios}"

    return new_train_df, val_df


# --------------------------------------------------------
# Encode Labels
# --------------------------------------------------------

def encode_labels(df, label_col="intent", encoder=None):
    """
    Convert string intent labels to integer ids.

    Pass an existing fitted `encoder` when encoding val/test, so the
    same label->id mapping is reused across all splits. Only fit a
    new encoder on train.
    """
    df = df.copy()

    if encoder is None:
        encoder = LabelEncoder()
        df["label"] = encoder.fit_transform(df[label_col])
    else:
        df["label"] = encoder.transform(df[label_col])

    return df, encoder


# --------------------------------------------------------
# Convert to Hugging Face Dataset
# --------------------------------------------------------

def convert_to_dataset(df, columns=("text", "label")):
    """Convert a pandas DataFrame into a Hugging Face Dataset."""
    keep_cols = list(columns)
    return Dataset.from_pandas(df[keep_cols].reset_index(drop=True))


# --------------------------------------------------------
# Tokenize
# --------------------------------------------------------

def tokenize_dataset(dataset, tokenizer, text_col="text", max_length=64):
    """
    Tokenize a Hugging Face Dataset.

    max_length=64 is generous for support-ticket-length text
    (most of our tickets are well under 30 tokens); short sequences
    keep training fast without losing information.
    """

    def _tokenize(batch):
        return tokenizer(
            batch[text_col],
            padding="max_length",
            truncation=True,
            max_length=max_length,
        )

    return dataset.map(_tokenize, batched=True)


# --------------------------------------------------------
# Compute Metrics (used by Trainer during eval)
# --------------------------------------------------------

def compute_metrics(eval_pred):
    """
    Accuracy + macro F1 — macro F1 matters more than accuracy here
    since intents are imbalanced (e.g. Refund has fewer scenarios
    than the other 7 intents).
    """
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)

    return {
        "accuracy": accuracy_score(labels, predictions),
        "macro_f1": f1_score(labels, predictions, average="macro", zero_division=0),
    }
