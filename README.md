# Spam Email Detector 📧

A clean end-to-end Machine Learning project that classifies emails as **Spam** or **Ham** (not spam), served with a simple Flask web app.

## How It Works

1. User enters the email text in the web UI.
2. Text is converted into numerical features using **TF-IDF** (unigrams + bigrams).
3. A trained classifier predicts whether it's **Spam** or **Ham** and displays the result instantly.

## Project Structure

```text
├── app.py                        # Flask web app
├── spam_model.joblib             # Trained model pipeline (vectorizer + classifier)
├── emails.csv                    # Dataset
├── spam-detection.ipynb          # Training, testing, and model selection
├── templates/
│   └── index.html                # Frontend UI
└── SpamGuard_Project_Proposal.pdf
```

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/Oxte7a/spamguard.git
cd spamguard
```

### 2. Install dependencies

```bash
pip install flask scikit-learn pandas numpy joblib
```

### 3. Run the app

```bash
python app.py
```

### 4. Open in browser

```text
http://127.0.0.1:5000
```

## Model & Training

- **Vectorization:** TF-IDF (`ngram_range=(1,2)`, `sublinear_tf=True`, `min_df=5`, `max_df=0.8`)
- **Models tested:** Logistic Regression, LinearSVC, KNN, and others
- **Best performance:** Over 98% accuracy on the test set
- **Saved as:** A full `Pipeline` (vectorizer + classifier) so the app can take raw text directly

## Tech Stack

- Python · scikit-learn · Flask · pandas · joblib
- HTML / CSS for the frontend
