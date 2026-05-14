"""
predict.py  –  Load saved model and classify new emails
Usage:
    python predict.py
    python predict.py --text "Congratulations you won a free iPhone"
"""

import joblib
import argparse
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("stopwords", quiet=True)
nltk.download("punkt",     quiet=True)

stemmer    = PorterStemmer()
stop_words = set(stopwords.words("english"))


def preprocess(text: str) -> str:
    text   = text.lower()
    tokens = nltk.word_tokenize(text)
    tokens = [stemmer.stem(t) for t in tokens if t.isalpha() and t not in stop_words]
    return " ".join(tokens)


def predict(text: str, model_path: str = "models/naive_bayes_spam.pkl") -> dict:
    pipeline = joblib.load(model_path)
    clean    = preprocess(text)
    label    = pipeline.predict([clean])[0]
    proba    = pipeline.predict_proba([clean])[0]
    return {
        "text"        : text,
        "prediction"  : "SPAM 🚨" if label == 1 else "HAM ✅",
        "spam_prob"   : round(proba[1] * 100, 2),
        "ham_prob"    : round(proba[0] * 100, 2),
    }


SAMPLE_EMAILS = [
    "Congratulations! You've won a $1000 Amazon gift card. Click now to claim.",
    "Hey, are you free for coffee tomorrow morning?",
    "URGENT: Your bank account needs immediate verification, click the link.",
    "The project meeting is rescheduled to 4pm on Thursday.",
    "Make $5000 a week working from home, no experience needed, guaranteed!",
    "Just checking in — hope you're doing well!",
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Spam Classifier")
    parser.add_argument("--text", type=str, default=None, help="Email text to classify")
    args = parser.parse_args()

    print("=" * 60)
    print("  Naive Bayes Spam Classifier — Predictions")
    print("=" * 60)

    emails = [args.text] if args.text else SAMPLE_EMAILS

    for email in emails:
        result = predict(email)
        print(f"\nEmail   : {result['text'][:70]}…" if len(result["text"]) > 70 else f"\nEmail   : {result['text']}")
        print(f"Result  : {result['prediction']}")
        print(f"Spam    : {result['spam_prob']}%  |  Ham: {result['ham_prob']}%")
        print("-" * 60)
