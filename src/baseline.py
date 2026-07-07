import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import classification_report

from sklearn.metrics import confusion_matrix

from sklearn.metrics import accuracy_score

from config import *
train = pd.read_csv(PROCESSED_DATA.parent / "train.csv")

test = pd.read_csv(PROCESSED_DATA.parent / "test.csv")
X_train = train["text"]

X_test = test["text"]
y_train = train["intent"]

y_test = test["intent"]
vectorizer = TfidfVectorizer()

X_train_vector = vectorizer.fit_transform(X_train)


X_test_vector = vectorizer.transform(X_test)
model = LogisticRegression(max_iter=1000)

model.fit(X_train_vector, y_train)
predictions = model.predict(X_test_vector)
print("Accuracy")

print(accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))
cm = confusion_matrix(y_test, predictions)

print(cm)
results = test.copy()

results["predicted_intent"] = predictions

misclassified = results[results["intent"] != results["predicted_intent"]]

misclassified[["text", "intent", "predicted_intent"]]
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

disp.plot(xticks_rotation=45)
plt.title("Logistic Regression Confusion Matrix")
plt.show()