import matplotlib.pyplot as plt
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_recall_fscore_support,
)
from sklearn.model_selection import StratifiedGroupKFold

from config import *


# -------------------------------------------------------
# Load Dataset
# -------------------------------------------------------

def load_data():
    """
    Load processed train and test datasets.
    """

    train = pd.read_csv(PROCESSED_DATA.parent / "train.csv")
    test = pd.read_csv(PROCESSED_DATA.parent / "test.csv")

    return train, test


# -------------------------------------------------------
# Cross Validation
# -------------------------------------------------------

def cross_validate_model(model, train_df):
    """
    Perform 5-Fold Stratified Group Cross Validation.

    Parameters
    ----------
    model : sklearn model

    train_df : pandas dataframe

    Returns
    -------
    Average Accuracy
    Average Macro F1
    """

    sgkf = StratifiedGroupKFold(
        n_splits=5,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    accuracies = []
    macro_f1s = []

    for fold, (train_idx, val_idx) in enumerate(

        sgkf.split(
            train_df,
            y=train_df["intent"],
            groups=train_df["scenario_id"],
        ),

        start=1,

    ):

        print(f"\n========== Fold {fold} ==========")

        fold_train = train_df.iloc[train_idx]
        fold_val = train_df.iloc[val_idx]

        X_train = fold_train["text"]
        y_train = fold_train["intent"]

        X_val = fold_val["text"]
        y_val = fold_val["intent"]

        vectorizer = TfidfVectorizer()

        X_train_vec = vectorizer.fit_transform(X_train)

        X_val_vec = vectorizer.transform(X_val)

        model.fit(X_train_vec, y_train)

        predictions = model.predict(X_val_vec)

        accuracy = accuracy_score(
            y_val,
            predictions,
        )

        _, _, macro_f1, _ = precision_recall_fscore_support(
            y_val,
            predictions,
            average="macro",
        )

        accuracies.append(accuracy)
        macro_f1s.append(macro_f1)

        print(f"Accuracy : {accuracy:.4f}")
        print(f"Macro F1 : {macro_f1:.4f}")

    print("\n==============================")

    print(f"Average Accuracy : {sum(accuracies)/len(accuracies):.4f}")

    print(f"Average Macro F1 : {sum(macro_f1s)/len(macro_f1s):.4f}")

    print("==============================")

    return (
        sum(accuracies) / len(accuracies),
        sum(macro_f1s) / len(macro_f1s),
    )


# -------------------------------------------------------
# Final Training
# -------------------------------------------------------

def train_final_model(model, train_df):
    """
    Train model on the complete training dataset.
    """

    vectorizer = TfidfVectorizer()

    X_train = train_df["text"]
    y_train = train_df["intent"]

    X_train_vec = vectorizer.fit_transform(X_train)

    model.fit(
        X_train_vec,
        y_train,
    )

    return model, vectorizer


# -------------------------------------------------------
# Final Evaluation
# -------------------------------------------------------

def evaluate_model(
    model,
    vectorizer,
    test_df,
):
    """
    Evaluate model on held-out test set.
    """

    X_test = test_df["text"]
    y_test = test_df["intent"]

    X_test_vec = vectorizer.transform(X_test)

    predictions = model.predict(X_test_vec)

    print("\n")
    print("=" * 60)
    print("FINAL TEST RESULTS")
    print("=" * 60)

    print(
        f"\nAccuracy : {accuracy_score(y_test,predictions):.4f}\n"
    )

    print(

        classification_report(
            y_test,
            predictions,
        )

    )

    cm = confusion_matrix(
        y_test,
        predictions,
    )

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=model.classes_,
    )

    plt.figure(figsize=(9, 7))

    disp.plot(
        xticks_rotation=45,
        cmap="Blues",
    )

    plt.title("Confusion Matrix")

    plt.show()

    results = test_df.copy()

    results["Predicted"] = predictions

    errors = results[
        results["intent"] != results["Predicted"]
    ]

    print("\nMisclassified Samples\n")

    print(

        errors[
            [
                "text",
                "intent",
                "Predicted",
            ]
        ]

    )

    return results


# -------------------------------------------------------
# Compare Models
# -------------------------------------------------------

def print_summary(
    model_name,
    cv_accuracy,
    cv_macro_f1,
):

    print("\n")
    print("=" * 60)

    print(model_name)

    print("=" * 60)

    print(f"Cross Validation Accuracy : {cv_accuracy:.4f}")

    print(f"Cross Validation Macro F1 : {cv_macro_f1:.4f}")