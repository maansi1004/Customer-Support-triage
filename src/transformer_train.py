import pandas as pd

from datasets import Dataset

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer
)

from sklearn.metrics import accuracy_score, precision_recall_fscore_support

from config import *
train_df = pd.read_csv(PROCESSED_DATA.parent / "train.csv")
val_df = pd.read_csv(PROCESSED_DATA.parent / "val.csv")
test_df = pd.read_csv(PROCESSED_DATA.parent / "test.csv")
label_list = sorted(train_df["intent"].unique())

label2id = {label: idx for idx, label in enumerate(label_list)}

id2label = {idx: label for label, idx in label2id.items()}
train_df["label"] = train_df["intent"].map(label2id)
val_df["label"] = val_df["intent"].map(label2id)
test_df["label"] = test_df["intent"].map(label2id)
train_dataset = Dataset.from_pandas(train_df)
val_dataset = Dataset.from_pandas(val_df)
test_dataset = Dataset.from_pandas(test_df)