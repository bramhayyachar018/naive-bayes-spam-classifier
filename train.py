"""
Naive Bayes Spam Classifier
===========================
Trains a Multinomial Naive Bayes model on email data,
evaluates it, and saves the model + plots.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import nltk
import joblib
import os
import warnings

warnings.filterwarnings("ignore")

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    roc_curve,
    auc,
)
from sklearn.pipeline import Pipeline
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# ── download NLTK resources ──────────────────────────────────────────────────
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)

OUTPUT_DIR = "outputs"
MODEL_DIR  = "models"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(MODEL_DIR,  exist_ok=True)

# ── 1. Load dataset ──────────────────────────────────────────────────────────
print("=" * 55)
print("  Naive Bayes Spam Classifier")
print("=" * 55)

df = pd.read_csv("data/emails.csv")
print(f"\n[1] Dataset loaded  →  {len(df)} samples")
print(df["label"].value_counts().to_string())

# ── 2. Pre-process text ──────────────────────────────────────────────────────
stemmer   = PorterStemmer()
stop_words = set(stopwords.words("english"))

def preprocess(text: str) -> str:
    text = text.lower()
    tokens = nltk.word_tokenize(text)
    tokens = [stemmer.stem(t) for t in tokens if t.isalpha() and t not in stop_words]
    return " ".join(tokens)

print("\n[2] Pre-processing text …")
df["clean_text"] = df["text"].apply(preprocess)

# ── 3. Encode labels & split ─────────────────────────────────────────────────
df["label_enc"] = (df["label"] == "spam").astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    df["clean_text"], df["label_enc"],
    test_size=0.25, random_state=42, stratify=df["label_enc"]
)
print(f"[3] Train: {len(X_train)}  |  Test: {len(X_test)}")

# ── 4. Build pipeline ─────────────────────────────────────────────────────────
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=3000, ngram_range=(1, 2))),
    ("nb",    MultinomialNB(alpha=0.5)),
])

# ── 5. Cross-validation ───────────────────────────────────────────────────────
print("\n[4] Running 5-fold cross-validation …")
cv_scores = cross_val_score(pipeline, df["clean_text"], df["label_enc"], cv=5, scoring="f1")
print(f"    F1 scores : {np.round(cv_scores, 3)}")
print(f"    Mean F1   : {cv_scores.mean():.3f}  ±  {cv_scores.std():.3f}")

# ── 6. Train & evaluate ───────────────────────────────────────────────────────
pipeline.fit(X_train, y_train)
y_pred  = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:, 1]

acc = accuracy_score(y_test, y_pred)
print(f"\n[5] Test Accuracy : {acc:.3f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["ham", "spam"]))

# ── 7. Save model ─────────────────────────────────────────────────────────────
joblib.dump(pipeline, f"{MODEL_DIR}/naive_bayes_spam.pkl")
print(f"[6] Model saved → {MODEL_DIR}/naive_bayes_spam.pkl")

# ── 8. Plots ──────────────────────────────────────────────────────────────────
PALETTE = {"spam": "#e74c3c", "ham": "#2ecc71"}
fig, axes = plt.subplots(2, 2, figsize=(13, 10))
fig.suptitle("Naive Bayes Spam Classifier — Results", fontsize=16, fontweight="bold", y=1.01)

# 8a. Confusion matrix
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(
    cm, annot=True, fmt="d", cmap="RdYlGn",
    xticklabels=["ham", "spam"], yticklabels=["ham", "spam"],
    ax=axes[0, 0], linewidths=1, linecolor="white",
)
axes[0, 0].set_title("Confusion Matrix", fontweight="bold")
axes[0, 0].set_xlabel("Predicted"); axes[0, 0].set_ylabel("Actual")

# 8b. ROC Curve
fpr, tpr, _ = roc_curve(y_test, y_proba)
roc_auc = auc(fpr, tpr)
axes[0, 1].plot(fpr, tpr, color="#e74c3c", lw=2, label=f"AUC = {roc_auc:.2f}")
axes[0, 1].plot([0, 1], [0, 1], "k--", lw=1)
axes[0, 1].set_title("ROC Curve", fontweight="bold")
axes[0, 1].set_xlabel("False Positive Rate"); axes[0, 1].set_ylabel("True Positive Rate")
axes[0, 1].legend(); axes[0, 1].set_xlim([0, 1]); axes[0, 1].set_ylim([0, 1.02])

# 8c. Class distribution
counts = df["label"].value_counts()
bars = axes[1, 0].bar(counts.index, counts.values,
                       color=[PALETTE["ham"], PALETTE["spam"]], edgecolor="white", width=0.5)
axes[1, 0].bar_label(bars, fontsize=12, fontweight="bold")
axes[1, 0].set_title("Class Distribution", fontweight="bold")
axes[1, 0].set_ylabel("Count"); axes[1, 0].set_ylim(0, max(counts.values) * 1.2)

# 8d. CV F1 scores bar
fold_labels = [f"Fold {i+1}" for i in range(len(cv_scores))]
colors = ["#2ecc71" if s >= cv_scores.mean() else "#e67e22" for s in cv_scores]
bars2 = axes[1, 1].bar(fold_labels, cv_scores, color=colors, edgecolor="white")
axes[1, 1].axhline(cv_scores.mean(), color="#e74c3c", linestyle="--", lw=1.5, label=f"Mean = {cv_scores.mean():.3f}")
axes[1, 1].bar_label(bars2, fmt="%.2f", fontsize=10, fontweight="bold")
axes[1, 1].set_title("Cross-Validation F1 Scores", fontweight="bold")
axes[1, 1].set_ylabel("F1 Score"); axes[1, 1].set_ylim(0, 1.15)
axes[1, 1].legend()

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/results.png", dpi=150, bbox_inches="tight")
plt.close()
print(f"[7] Plots saved → {OUTPUT_DIR}/results.png")

print("\n✅  Training complete!\n")
