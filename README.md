# 📧 Naive Bayes Spam Classifier

A simple, end-to-end Machine Learning project that classifies emails as **spam** or **ham (not spam)** using a **Multinomial Naive Bayes** model.

---

## 📂 Folder Structure

```
naive_bayes_spam/
│
├── data/
│   └── emails.csv          # Labelled email dataset (50 samples)
│
├── models/
│   └── naive_bayes_spam.pkl  # Saved trained model (after running train.py)
│
├── outputs/
│   ├── results.png          # Confusion matrix, ROC, CV scores
│   └── word_freq.png        # Top words per class (from explore.py)
│
├── train.py                 # Train, evaluate, and save the model
├── predict.py               # Load model and classify new emails
├── explore.py               # EDA — word frequency charts
├── requirements.txt         # All pip dependencies
└── README.md
```

---

## ⚙️ Setup

### 1. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # Mac / Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Project

### Step 1 — Explore the data
```bash
python explore.py
```
Generates `outputs/word_freq.png` showing top words in spam vs ham emails.

### Step 2 — Train the model
```bash
python train.py
```
- Preprocesses text (lowercase, stemming, stopword removal)
- Trains a **TF-IDF + Multinomial Naive Bayes** pipeline
- Runs 5-fold cross-validation
- Saves model to `models/naive_bayes_spam.pkl`
- Saves plots to `outputs/results.png`

### Step 3 — Predict on new emails
```bash
# Run on built-in sample emails
python predict.py

# Or pass your own email text
python predict.py --text "You have won a free iPhone! Click here to claim"
```

---

## 🧠 How Naive Bayes Works

**Bayes' Theorem:**
```
P(spam | words) ∝ P(spam) × P(words | spam)
```

The model:
1. Learns the probability of each word appearing in spam vs ham
2. For a new email, multiplies those probabilities together
3. Picks the class with the higher probability

**Multinomial NB** is perfect for text because it handles word counts naturally.

---

## 📊 Key Features
| Feature | Detail |
|---|---|
| Algorithm | Multinomial Naive Bayes |
| Vectorizer | TF-IDF (unigrams + bigrams) |
| Text preprocessing | Lowercase, stemming, stopword removal |
| Evaluation | Accuracy, F1, ROC-AUC, 5-fold CV |
| Persistence | joblib model saving/loading |

---

## 📦 Dependencies
```
pandas          — data loading and manipulation
numpy           — numerical operations
scikit-learn    — ML model, vectorizer, metrics
matplotlib      — plotting
seaborn         — heatmaps
nltk            — text preprocessing
wordcloud       — optional word cloud visualizations
joblib          — model saving/loading
```
