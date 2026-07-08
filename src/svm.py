from sklearn.svm import LinearSVC

from baseline_utils import (
    load_data,
    cross_validate_model,
    train_final_model,
    evaluate_model,
    print_summary,
)

from config import *


def main():

    # ----------------------------------
    # Load Dataset
    # ----------------------------------

    train_df, test_df = load_data()

    # ----------------------------------
    # Create Model
    # ----------------------------------

    model = LinearSVC(
        random_state=RANDOM_STATE,
    )

    # ----------------------------------
    # Cross Validation
    # ----------------------------------

    cv_accuracy, cv_macro_f1 = cross_validate_model(
        model,
        train_df,
    )

    print_summary(
        "Linear SVM",
        cv_accuracy,
        cv_macro_f1,
        zero_division=0
    )

    # ----------------------------------
    # Train on Full Training Set
    # ----------------------------------

    model, vectorizer = train_final_model(
        model,
        train_df,
    )

    # ----------------------------------
    # Evaluate on Held-out Test Set
    # ----------------------------------

    evaluate_model(
        model,
        vectorizer,
        test_df,
        zero_division=0,
    )


if __name__ == "__main__":
    main()
import numpy as np

# print(f"Average Accuracy : {np.mean(cv_accuracy):.4f}")
# print(f"Std Accuracy     : {np.std(cv_accuracy):.4f}")

# print(f"Average Macro F1 : {np.mean(cv_macro_f1):.4f}")
# print(f"Std Macro F1     : {np.std(cv_macro_f1):.4f}")