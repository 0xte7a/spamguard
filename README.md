# 📧 Spam Email Detector

An end-to-end Machine Learning web application that classifies emails as **Spam** or **Ham** (legitimate) using NLP and serves predictions through a Flask interface.

---

## 📖 Overview

Spam Email Detector is a text classification project built with **scikit-learn** and deployed using **Flask**. It processes raw email text, extracts TF-IDF features, and predicts whether the message is spam or not.

The project covers the complete ML lifecycle:

- Data exploration and preprocessing
- Feature extraction using TF-IDF
- Model training and hyperparameter tuning
- Evaluation on a held-out test set
- Deployment as a web application

---

## ⚙️ How It Works

1. The user enters email text through the web interface.
2. The text is transformed into numerical features using **TF-IDF Vectorization** (unigrams + bigrams).
3. A trained classifier (inside a full `Pipeline`) predicts the class:
   - `1` → **Spam**
   - `0` → **Ham**
4. The result is displayed immediately with a clear explanation.

---

## 📂 Project Structure

```text
├── app.py                        # Flask web application
├── spam_model.joblib             # Trained Pipeline (vectorizer + classifier)
├── emails.csv                    # Dataset
├── spam-detection.ipynb          # EDA, training, evaluation
├── templates/
│   └── index.html                # Web UI
└── SpamGuard_Project_Proposal.pdf
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Oxte7a/spamguard.git
cd spamguard
```

### 2. Install dependencies

```bash
pip install flask scikit-learn pandas numpy joblib
```

### 3. Run the application

```bash
python app.py
```

### 4. Open in your browser

```text
http://127.0.0.1:5000
```

Paste an email into the text area and click **Check Email**.

---

## 🧠 Model Details

| Component | Details |
|---|---|
| **Vectorizer** | TF-IDF (`ngram_range=(1,2)`, `sublinear_tf=True`, `min_df=5`, `max_df=0.8`) |
| **Models Tested** | Logistic Regression, LinearSVC, KNN, Naive Bayes |
| **Best Accuracy** | > 98% on the test set |
| **Saved Format** | Full `Pipeline` (vectorizer + classifier) via `joblib` |

Saving the full pipeline allows the app to accept raw text directly without manual preprocessing.

---

## 🛠 Tech Stack

| Category | Tools |
|---|---|
| **Language** | Python |
| **ML / NLP** | scikit-learn, pandas, numpy |
| **Web Framework** | Flask |
| **Model Persistence** | joblib |
| **Frontend** | HTML5, CSS3, Jinja2 |

---

## 📊 Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
