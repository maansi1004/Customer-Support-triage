import re
import pandas as pd

from sklearn.model_selection import StratifiedGroupKFold

from config import *


# --------------------------------------------------------
# Load Dataset
# --------------------------------------------------------

def load_dataset():
    """Load the raw HCSTD dataset."""
    return pd.read_csv(RAW_DATA)


# --------------------------------------------------------
# Text Cleaning
# --------------------------------------------------------

def clean_text(text):
    """
    Minimal preprocessing.

    We intentionally keep Hinglish spellings,
    punctuation and natural language variations.

    Heavy preprocessing is avoided because
    transformer models learn from raw text.
    """

    text = str(text)

    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    return text


def preprocess_dataframe(df):

    df = df.copy()

    df["text"] = df["text"].apply(clean_text)

    return df


# --------------------------------------------------------
# Train/Test Split
# --------------------------------------------------------

def create_train_test_split(df):
    """
    Create one held-out test set.

    Properties:

    ✓ No scenario leakage

    ✓ Approximately stratified by intent

    ✓ Test set never touched again
    """

    sgkf = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    train_idx, test_idx = next(
        sgkf.split(
            X=df,
            y=df["intent"],
            groups=df["scenario_id"],
        )
    )

    train_df = df.iloc[train_idx].reset_index(drop=True)

    test_df = df.iloc[test_idx].reset_index(drop=True)

    return train_df, test_df


# --------------------------------------------------------
# Leakage Check
# --------------------------------------------------------

def verify_split(train_df, test_df):

    train_groups = set(train_df["scenario_id"])

    test_groups = set(test_df["scenario_id"])

    overlap = train_groups.intersection(test_groups)

    assert len(overlap) == 0, \
        f"Scenario leakage detected: {overlap}"

    print("✓ No scenario leakage detected.")


# --------------------------------------------------------
# Statistics
# --------------------------------------------------------

def print_statistics(name, df):

    print("\n" + "=" * 60)

    print(name.upper())

    print("=" * 60)

    print(f"Samples      : {len(df)}")

    print(f"Scenarios    : {df['scenario_id'].nunique()}")

    print(f"Intents      : {df['intent'].nunique()}")

    print("\nIntent Distribution")

    print(
        df["intent"]
        .value_counts(normalize=True)
        .sort_index()
        .round(3)
    )


# --------------------------------------------------------
# Save
# --------------------------------------------------------

def save_split(train_df, test_df):

    output_dir = PROCESSED_DATA.parent

    output_dir.mkdir(parents=True, exist_ok=True)

    train_df.to_csv(output_dir / "train.csv", index=False)

    test_df.to_csv(output_dir / "test.csv", index=False)


# --------------------------------------------------------
# Main
# --------------------------------------------------------

def main():

    print("=" * 60)

    print("HCSTD PREPROCESSING")

    print("=" * 60)

    print("\nLoading dataset...")

    df = load_dataset()

    print(f"Loaded {len(df)} samples.")

    assert "scenario_id" in df.columns

    assert df["scenario_id"].notna().all()

    print("\nCleaning text...")

    df = preprocess_dataframe(df)

    print("\nCreating train/test split...")

    train_df, test_df = create_train_test_split(df)

    verify_split(train_df, test_df)

    save_split(train_df, test_df)

    print_statistics("Train", train_df)

    print_statistics("Test", test_df)

    print("\nDatasets saved successfully.")

    print("\nNext step:")

    print("Use 5-fold StratifiedGroupKFold cross-validation on train.csv.")

    print("Evaluate only once on test.csv.")


if __name__ == "__main__":
    main()