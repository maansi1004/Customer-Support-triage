import pandas as pd
import matplotlib.pyplot as plt

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)

from config import *


def load_data():
    train = pd.read_csv(PROCESSED_DATA.parent / "train.csv")
    test = pd.read_csv(PROCESSED_DATA.parent / "test.csv")
    return train, test


def main():

    # ----------------------------
    # Load data
    # ----------------------------
    train, test = load_data()

    X_train = train["text"]
    X_test = test["text"]

    y_train = train["intent"]
    y_test = test["intent"]

    # ----------------------------
    # TF-IDF Vectorization
    # ----------------------------
    vectorizer = TfidfVectorizer()

    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # ----------------------------
    # Train Model
    # ----------------------------
    model = LinearSVC(random_state=RANDOM_STATE)

    model.fit(X_train_vec, y_train)

    # ----------------------------
    # Prediction
    # ----------------------------
    predictions = model.predict(X_test_vec)

    # ----------------------------
    # Evaluation
    # ----------------------------
    print("=" * 60)
    print("Linear SVM Results")
    print("=" * 60)

    accuracy = accuracy_score(y_test, predictions)

    print(f"\nAccuracy : {accuracy:.4f}\n")

    print(classification_report(y_test, predictions))

    # ----------------------------
    # Confusion Matrix
    # ----------------------------
    cm = confusion_matrix(y_test, predictions)

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=model.classes_
    )

    plt.figure(figsize=(8, 6))
    disp.plot(cmap="Blues", xticks_rotation=45)
    plt.title("Linear SVM Confusion Matrix")
    plt.show()

    # ----------------------------
    # Misclassified Samples
    # ----------------------------
    results = test.copy()

    results["Predicted"] = predictions

    errors = results[
        results["intent"] != results["Predicted"]
    ]

    print("\nMisclassified Samples\n")

    print(errors[["text", "intent", "Predicted"]])


if __name__ == "__main__":
    main()