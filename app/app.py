"""Small web app: type a message and see what each saved model predicts."""
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from cleaning import clean

ROOT = Path(__file__).resolve().parent.parent
MODELS = {
    "Naive Bayes": joblib.load(ROOT / "models" / "naive_bayes.joblib"),
    "Linear SVM": joblib.load(ROOT / "models" / "linear_svm.joblib"),
}

EXAMPLES = {
    "A prize message": "WINNER! You have been selected for a £500 prize. Call 09061701461 now to claim.",
    "A parcel text": "Your parcel is waiting. Text COLLECT to 87121 to get it today. 150p/msg",
    "Meeting a friend": "Hey, are we still meeting at 7? I'll bring the notes.",
    "A missed call": "Sorry I missed your call, my phone was off. Call you later",
    "Free match tickets": "Free entry to the match this weekend, reply if you want to come with us",
    "Nokia phone": "Nokia phone is lovly..",
}


def test_set_results():
    # Same split as notebooks/03_model.ipynb (same seed), so these are the same test messages the models never trained on.
    df = pd.read_csv(ROOT / "spam_clean.csv")
    _, X_test, _, y_test = train_test_split(
        df["text"], df["is_spam"], test_size=0.2, stratify=df["is_spam"], random_state=42
    )
    scores, mistakes = {}, {}
    for name, model in MODELS.items():
        pred = model.predict(X_test)
        scores[name] = {
            "Precision": precision_score(y_test, pred), "Recall": recall_score(y_test, pred),
            "F1": f1_score(y_test, pred), "Accuracy": accuracy_score(y_test, pred),
        }
        wrong = X_test[pred != y_test]
        mistakes[name] = [{"text": t, "real": "spam" if y_test[i] else "not spam"} for i, t in wrong.items()]
    return scores, mistakes


SCORES, MISTAKES = test_set_results()
app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html", examples=EXAMPLES, scores=SCORES, mistakes=MISTAKES)


@app.post("/predict")
def predict():
    cleaned = clean(request.json.get("text", ""))
    return jsonify({
        "cleaned": cleaned,
        "predictions": {name: "spam" if model.predict([cleaned])[0] else "not spam" for name, model in MODELS.items()},
    })


if __name__ == "__main__":
    app.run()
