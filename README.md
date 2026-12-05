# Spam classifier: Naive Bayes vs linear SVM

Data mining course project. Classifies messages from `spam.csv` as spam or not spam, compares Naive Bayes with a linear SVM, and presents the results in a small local web app.

## Pipeline

1. Explore the data
2. Clean the data
3. Split, then transform (fitted on training data only)
4. Train Naive Bayes and a linear SVM
5. Evaluate and improve
6. Web UI for the presentation

## How to run

Install the dependencies (Python 3) from the project folder:

```
pip install -r requirements.txt
```

Run the notebooks in `notebooks/` in order (they are saved with their outputs, so you can also just read them):

1. `01_explore.ipynb`: what is in the data
2. `02_clean.ipynb`: fixes the data and saves `spam_clean.csv`
3. `03_model.ipynb`: split, TF-IDF, both models, tuning, final test, saves `models/`

Then start the web app and open http://127.0.0.1:5000:

```
cd app
python app.py
```

## Results

On the test set (1,028 messages, 124 spam). Scores are for the spam class.

| Model | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| Naive Bayes (alpha = 0.03) | 0.974 | 0.895 | 0.933 | 0.984 |
| Linear SVM (C = 1, balanced) | 0.958 | 0.919 | 0.938 | 0.985 |
| Always "not spam" (baseline) | 0 | 0 | 0 | 0.879 |
