"""
explore.py  –  Exploratory Data Analysis on the spam dataset
Generates word frequency charts and saves them to outputs/
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re, os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/emails.csv")

def top_words(texts, n=15):
    words = []
    for t in texts:
        words.extend(re.findall(r'\b[a-z]{3,}\b', t.lower()))
    # strip super-common words for visual clarity
    boring = {"the","and","you","your","for","this","that","are","have",
               "with","from","will","not","our","can","has","but","been"}
    words = [w for w in words if w not in boring]
    return Counter(words).most_common(n)

spam_words = top_words(df[df.label == "spam"]["text"])
ham_words  = top_words(df[df.label == "ham"]["text"])

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Top Words by Category", fontsize=15, fontweight="bold")

for ax, data, title, color in [
    (axes[0], spam_words, "SPAM Emails", "#e74c3c"),
    (axes[1], ham_words,  "HAM Emails",  "#2ecc71"),
]:
    words, counts = zip(*data)
    bars = ax.barh(words[::-1], counts[::-1], color=color, edgecolor="white")
    ax.bar_label(bars, fontsize=9)
    ax.set_title(title, fontweight="bold", color=color)
    ax.set_xlabel("Frequency")
    ax.spines[["top","right"]].set_visible(False)

plt.tight_layout()
plt.savefig("outputs/word_freq.png", dpi=150, bbox_inches="tight")
plt.close()

print("✅  EDA plot saved → outputs/word_freq.png")
print(f"\nDataset stats:\n{df['label'].value_counts().to_string()}")
print(f"\nAverage email length (chars):")
print(df.groupby("label")["text"].apply(lambda x: x.str.len().mean()).round(1).to_string())
