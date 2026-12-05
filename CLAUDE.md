# Spam Classifier: Naive Bayes vs SVM

Data mining course project. Goal: classify messages as spam or not spam, compare Naive Bayes and a linear SVM, and present the work in a polished web UI.

## How we work (important)
- We choose the techniques together. At each step, present a few options with their trade-offs and a recommendation, then wait for my choice before writing code. Do not build ahead.
- Work through the steps in order. Finish and verify each step before starting the next.
- After each step, tell me in two or three sentences what you did and why.
- After each step, tell me whether I should commit and push to GitHub, and suggest a commit message. Never commit or push yourself unless I ask.

## Ground rules
- The dataset is `spam.csv` in this folder. Inspect it; do not assume its format or column names.
- I am a student and need to understand and explain every step. Keep code readable, with short comments that explain why, not what.
- Python and scikit-learn. Fixed random seed everywhere so results are reproducible.
- Keep documents short, including the README.

## The pipeline
1. **Explore the data**: size, columns, class balance, missing values, duplicates, examples, text length and common words per class.
2. **Clean the data**: fix columns and labels, remove duplicates (before the split, so the same message can't be in both train and test), clean the text.
3. **Split, then transform**: stratified train/test split first. Anything that learns from the data (vocabulary, TF-IDF weights, scaling) is fitted on the training set only, to avoid leakage.
4. **Model**: Naive Bayes (MultinomialNB) vs linear SVM. Same split, same features, same metrics for both.
5. **Evaluate and improve**:
   - Compare against a baseline that always predicts "not spam".
   - Classes are imbalanced, so report precision, recall, F1 and the confusion matrix alongside accuracy. Also training and prediction time.
   - Improve only with cross-validation on the training set. The test set is used once, at the end, to report final numbers.
   - Look at the misclassified messages; going back to cleaning or transforming is expected.
   - Explain in plain English which model wins, where each one fails and why that fits how it works, and what a false positive (real mail marked spam) costs versus a false negative.
6. **UI for presentation**: a small local web app (Flask or FastAPI, plain HTML/CSS/JS). It loads saved models instead of retraining. Exact sections are chosen together when we get there.

## Design rules
- Use the frontend-design skill for all UI work, and the dataviz skill for charts, with consistent colors for each model.
- It must NOT look like generic AI output: no purple-to-blue gradients, no Inter or Roboto, no stock card grids with emoji icons, no centered hero with a glowing button.
- State one clear aesthetic direction in one sentence before coding (for example editorial, or a mail-sorting desk), with a distinctive font pairing, a restrained palette, and real contrast between heading and body sizes.
- Check the result in a browser at desktop and phone widths before calling it done.

## Final check
- Run everything from scratch once to confirm it works end to end.
- README: how to run it, and the results table.
