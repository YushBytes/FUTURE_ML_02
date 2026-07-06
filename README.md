# Customer Support Ticket Classifier & Prioritizer
### ML-Powered Decision Support System | FUTURE_ML_2 Project

---

## What This Project Does

Automatically **classifies** and **prioritizes** customer support tickets using Natural Language Processing (NLP) and Machine Learning — exactly like real SaaS companies use.

| Input | Output |
|-------|--------|
| "I was charged twice this month!" | **Category:** Billing / **Priority:** High |
| "App crashes when uploading files" | **Category:** Technical Issue / **Priority:** High |
| "Do you offer student discounts?" | **Category:** General Query / **Priority:** Low |

---

## Project Structure

```
FUTURE_ML_2/
|-- support_ticket_classifier.ipynb   <- Main Jupyter Notebook (run this!)
|-- generate_dataset.py               <- Generates synthetic dataset
|-- support_tickets.csv               <- 1,200 ticket dataset (auto-generated)
|-- eda_overview.png                  <- EDA charts (created when notebook runs)
|-- wordclouds.png                    <- Word clouds per category
|-- category_model_comparison.png     <- Model benchmark charts
|-- confusion_matrix_category.png     <- Confusion matrix
|-- confusion_matrix_priority.png     <- Priority confusion matrix
|-- tfidf_vs_bow.png                  <- TF-IDF vs BoW comparison
|-- feature_importance.png            <- Top predictive words
|-- final_dashboard.png               <- Results dashboard
```

---

## ML Pipeline

```
Raw Ticket Text
     |
     v
[Step 1] Load & EDA
     |
     v
[Step 2] Text Cleaning (lowercase, remove URLs, lemmatize, stopwords)
     |
     v
[Step 3] Feature Extraction
         |- TF-IDF Vectorizer (1+2 grams, 5000 features)
         `- Bag of Words Vectorizer (for comparison)
     |
     v
[Step 4] Train 4 Models (per task):
         |- Naive Bayes
         |- Logistic Regression
         |- Linear SVM
         `- Random Forest
     |
     v
[Step 5] Evaluate (Accuracy, F1, Precision, Recall, 5-Fold CV)
     |
     v
[Step 6] Feature Importance Analysis
     |
     v
[Step 7] Predict on new tickets (Category + Priority)
```

---

## How to Run

### 1. Generate the dataset (already done, skip if CSV exists)
```bash
python generate_dataset.py
```

### 2. Open the notebook
```bash
jupyter notebook support_ticket_classifier.ipynb
```

### 3. Run All Cells
- Kernel -> Restart & Run All

---

## Libraries Used

| Library | Purpose |
|---------|---------|
| `pandas` | Data loading and manipulation |
| `nltk` | Tokenization, lemmatization, stopwords |
| `scikit-learn` | TF-IDF, BoW, all ML models, evaluation |
| `matplotlib` / `seaborn` | All visualizations |
| `wordcloud` | Word cloud generation |

---

## Dataset

- **1,200 synthetic support tickets** across 4 categories
- **Categories:** Billing, Technical Issue, Account, General Query
- **Priority:** High, Medium, Low (assigned based on keyword patterns)
- Mimics real-world ticket distributions found in SaaS helpdesks

---

## Models Evaluated

For both **Category** and **Priority** prediction:

1. **Naive Bayes** - Fast baseline, good for text
2. **Logistic Regression** - Strong linear baseline with interpretability
3. **Linear SVM** - Best for high-dimensional text data
4. **Random Forest** - Non-linear ensemble method

---

## Business Impact

- **Instant triage**: No manual sorting needed
- **High-priority tickets** flagged automatically and escalated
- **Right team** gets the ticket on first contact
- **Scales** to thousands of tickets per day
- Reduces agent backlog by **60-80%** in real deployments
