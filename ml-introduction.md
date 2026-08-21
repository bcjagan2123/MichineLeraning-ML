# Machine Learning — Introduction and Classification

Machine learning (ML) is a field of computer science in which systems learn patterns from data and use those patterns to make predictions or decisions without being explicitly programmed for each case.

## 1. What is Machine Learning?

Machine Learning is the process of finding useful patterns in historical data and using them to make predictions on new or unseen data.

### Simple flow

Historical Data
↓
Find Patterns
↓
Train ML Model
↓
Evaluate Model
↓
Predict Future Results

### Example
- Spam detection in email
- Loan approval prediction
- Fraud detection in banking
- Sales forecasting

### Key idea
If a task is too complex to write rule-based logic for, but historical data is available, ML can help learn the pattern automatically.

---

## 2. First Step: Understand the Business Problem

Before selecting an ML method, first understand exactly what the business wants to predict.

### Example: Banking
A bank wants to decide whether a customer is eligible for a loan.

### Input features
- Credit score
- Salary or income
- Education
- Employment status
- Credit history
- Number of dependents
- Loan amount and duration

### Output/Target
- Eligible → Yes
- Not Eligible → No

### Why this matters
The target is a category, not a number. That means the problem is a classification problem.

### Business rule
The value to predict must be clearly defined before choosing the algorithm.

---

## 3. How to Identify an ML Project

Use this step-by-step decision process.

### Step 1: Is the data structured?
- Rows and columns present → Structured
- Otherwise → Unstructured

### Step 2: Is the data sequential?
- Yes → Sequential
- No → Non-sequential

### Step 3: Is the target/output present?
- Yes → Labeled
- No → Unlabeled

### Step 4: If labeled, what is the output type?
- Numeric/continuous → Regression
- Categorical/text → Classification

### Standard pattern summary
- Structured + Labeled + Numeric output → Regression
- Structured + Labeled + Categorical output → Classification
- Structured + Unlabeled → Clustering / Association Rules / Recommendation Systems
- Structured + Sequential + Labeled → Time Series Forecasting

### Worked examples
- Predict house price → Regression
- Predict loan approval → Classification
- Group customers by behavior → Clustering
- Predict future sales over time → Time Series Forecasting

---

## 4. Six Major ML Project Types

### 1) Regression
- Structured data
- Labeled data
- Numeric or continuous target
- Example: Predict the price of a house

### 2) Classification
- Structured data
- Labeled data
- Categorical target
- Example: Predict whether a customer will default on a loan

### 3) Clustering
- Structured data
- Unlabeled data
- Example: Group customers into similar buying patterns

### 4) Association Rules
- Structured data
- Unlabeled data
- Example: People who buy bread often also buy butter

### 5) Recommendation Systems
- Structured data
- Unlabeled data
- Example: Suggest movies or products based on user behavior

### 6) Time Series Forecasting
- Sequential data
- Labeled data
- Example: Forecast next month's sales using past monthly sales

---

## 5. Labeled vs. Unlabeled Data

### Labeled Data
A labeled dataset has the correct answer already available in the target column.

Example:

| Salary | Credit Score | Loan Status |
|--------|--------------|-------------|
| 80000  | 750          | Yes         |
| 40000  | 580          | No          |

Here, Loan Status is the label.

The model learns from examples where the correct output is already known.

### Unlabeled Data
An unlabeled dataset does not contain the target/output variable.

Example:

| Salary | Credit Score |
|--------|--------------|
| 80000  | 750          |
| 40000  | 580          |

Here, the model does not know the correct label and must detect patterns on its own.

### Key definition
- Label = output/target is available
- Unlabeled = output/target is not available

### Simple comparison
- Labeled data = guided learning
- Unlabeled data = discovery without target answers

---

## 6. Regression

Regression is used when the target variable is numeric or continuous.

### Examples
- House price → $450,000
- Salary → $85,000
- Temperature → 72.5°C
- Sales → $125,500

### Definition
A problem is regression when the model predicts a continuous numeric value.

### Shortcut
Numeric output → Regression

### Better example
"How much will this house cost?"
This is regression because the answer is a number such as $420,000.

---

## 7. Classification

Classification is used when the target variable is categorical or textual.

### Examples
- Loan eligibility → Yes/No
- Email → Spam/Not Spam
- Disease result → Positive/Negative
- Customer behavior → Churn/No Churn

### Definition
A problem is classification when the model predicts a class or category.

### Shortcut
Categorical output → Classification

### Better example
"Will this customer default on the loan?"
This is classification because the answer is Yes or No.

---

## 8. Classification — Loan Example (Worked Example)

### Business problem
A bank wants to predict whether a customer is eligible for a loan.

### Data table
| Customer | Credit Score | Income | Education | Employment | Loan Status |
|----------|--------------|--------|-----------|------------|-------------|
| C1       | 780          | 90000  | Graduate | Full-time  | Yes         |
| C2       | 620          | 45000  | High School | Part-time | No          |
| C3       | 710          | 67000  | Graduate | Full-time  | Yes         |
| C4       | 540          | 40000  | School    | Unemployed | No          |

### Why this is classification
- The dataset is structured
- It is not sequential data
- The target variable is available
- The target is categorical: Yes or No

So:
Structured + Non-sequential + Labeled + Categorical output = Classification

### Interpretation
The model is not predicting a numeric amount. It is predicting a class: Yes or No.

---

## 9. Classification Model Evaluation

After training a classification model, we compare the actual result with the predicted result.

### Evaluation idea
Actual Result
vs
Predicted Result

This comparison helps us measure how good the model is.

### Example
A model predicts whether 100 customers will repay a loan. We compare each predicted result with the actual result.

This is where the confusion matrix becomes useful.

---

## 9. Classification Model Evaluation

After training a classification model, we compare:

Actual Result vs Predicted Result

This comparison tells us how well the model is performing.

The main evaluation tool is the confusion matrix.

---

## 10. TP, TN, FP, FN — Most Important Terms

These four terms are the foundation of classification metrics.

### Meaning of TRUE and FALSE
- TRUE = Correct
- FALSE = Wrong

### Meaning of POSITIVE and NEGATIVE
- POSITIVE = Model predicted Positive
- NEGATIVE = Model predicted Negative

### Terms
- TP — True Positive
  - Actual = Positive
  - Predicted = Positive
  - Correct positive prediction

- TN — True Negative
  - Actual = Negative
  - Predicted = Negative
  - Correct negative prediction

- FP — False Positive
  - Actual = Negative
  - Predicted = Positive
  - Wrong positive prediction

- FN — False Negative
  - Actual = Positive
  - Predicted = Negative
  - Wrong negative prediction

### Memory trick
- First word = Correct or Wrong
- Second word = What the model predicted

### Example
If a patient actually has a disease and the model predicts disease, it is TP.
If the patient does not have the disease and the model predicts disease, it is FP.

---

## 11. Confusion Matrix

A confusion matrix is a table that compares actual and predicted class labels.

| Actual \ Predicted | Positive | Negative |
|-------------------|----------|----------|
| Positive           | TP       | FN       |
| Negative           | FP       | TN       |

### Why it matters
The confusion matrix tells us:
- how many predictions were correct
- which errors the model is making
- whether one class is being missed more than the other

### Example
In spam detection:
- TP = spam email correctly detected as spam
- FN = spam email incorrectly marked as not spam
- FP = normal email incorrectly marked as spam
- TN = normal email correctly marked as not spam

---

## 12. Accuracy

### Question
How many predictions were correct overall?

### Formula
Accuracy = (TP + TN) / (TP + TN + FP + FN)

### Example
If 100 predictions are made and 90 are correct:

Accuracy = 90 / 100 = 0.90 = 90%

### Important note
Accuracy alone can be misleading in imbalanced datasets.

---

## 13. Misclassification Rate

### Question
How many predictions were incorrect overall?

### Formula
Misclassification Rate = (FP + FN) / (TP + TN + FP + FN)

For binary classification:
Misclassification Rate = 1 - Accuracy

### Example
If 10 out of 100 predictions are wrong:
Misclassification Rate = 10 / 100 = 10%

---

## 14. Precision

### Question
When the model predicts Positive, how often is it actually Positive?

### Formula
Precision = TP / (TP + FP)

### Interpretation
Among all predicted positives, how many were truly positive?

### Example
If the model predicts 10 spam emails and 8 are actually spam:
Precision = 8 / 10 = 0.80 = 80%

### Shortcut
Predicted Positive → How many were actually Positive?

---

## 15. Recall

### Question
Out of all actual Positive cases, how many did the model correctly identify?

### Formula
Recall = TP / (TP + FN)

### Interpretation
Among all actual positives, how many were detected by the model?

### Example
If there are 20 actual spam emails and the model finds 15:
Recall = 15 / 20 = 0.75 = 75%

### Shortcut
Actual Positive → How many did the model find?

---

## 16. Precision vs Recall

### Precision
Precision focuses on predicted positives.

Question:
"Of everything I predicted as Positive, how much was actually Positive?"

### Recall
Recall focuses on actual positives.

Question:
"Of everything that was actually Positive, how much did I correctly identify?"

### Key idea
- Precision = quality of positive predictions
- Recall = coverage of positive cases

A model may have high precision and low recall, or vice versa.

---

## 17. TPR, TNR, Sensitivity, and Specificity

### True Positive Rate (TPR)
TPR = TP / (TP + FN)

This is also called:
- Recall for the Positive class
- Sensitivity

### True Negative Rate (TNR)
TNR = TN / (TN + FP)

This is also called:
- Recall for the Negative class
- Specificity

### Standard names
- TPR = True Positive Rate = Sensitivity
- TNR = True Negative Rate = Specificity

### Why it matters
These metrics tell us how well the model performs for each class separately.

---

## 18. False Positive Rate (FPR)

### Formula
FPR = FP / (FP + TN)

Also:
FPR = 1 - TNR

### Interpretation
This measures how often the model incorrectly predicts Positive when the true class is Negative.

---

## 19. False Negative Rate (FNR)

### Formula
FNR = FN / (FN + TP)

### Interpretation
This measures how often the model incorrectly predicts Negative when the true class is Positive.

---

## 20. F1 Score

The F1 Score combines Precision and Recall into one metric.

### Formula
F1 Score = 2 × (Precision × Recall) / (Precision + Recall)

### Interpretation
F1 is useful when we need balance between precision and recall.

### Example
If a model has:
- Precision = 0.80
- Recall = 0.75

F1 = 2 × (0.80 × 0.75) / (0.80 + 0.75)
F1 = 1.2 / 1.55 = 0.77

---

## 21. Balanced vs. Imbalanced Data

### Balanced Data
Classes are fairly evenly represented.

Example:
- Positive = 50%
- Negative = 50%

In balanced data, accuracy is often meaningful.

### Imbalanced Data
One class appears much more often than the other.

Example:
- Negative = 99%
- Positive = 1%

### Problem
A model that predicts everything as Negative may reach 99% accuracy, but still fail completely on positive cases.

### Lesson
For imbalanced data, focus on metrics such as Precision, Recall, F1, and class-specific metrics instead of using accuracy alone.

---

## 22. Complete Classification Metric Cheat Sheet

### Accuracy
Accuracy = (TP + TN) / (TP + TN + FP + FN)

### Misclassification Rate
Misclassification Rate = (FP + FN) / (TP + TN + FP + FN)

### Precision
Precision = TP / (TP + FP)

### Recall
Recall = TP / (TP + FN)

### TPR
TPR = TP / (TP + FN)

### Sensitivity
Sensitivity = TP / (TP + FN)

### TNR
TNR = TN / (TN + FP)

### Specificity
Specificity = TN / (TN + FP)

### FPR
FPR = FP / (FP + TN)

### FNR
FNR = FN / (FN + TP)

### F1 Score
F1 = 2 × (Precision × Recall) / (Precision + Recall)

---

## 23. Business Problem Determines the Metric

Do not pick a metric just because it gives a higher number.

The business problem decides which error is more expensive.

### Example
In medical diagnosis:
- A False Negative may be dangerous because a patient with the disease is classified as healthy.

In fraud detection:
- A False Positive may be expensive because a genuine transaction is blocked.

### Key lesson
- If missing a positive case is costly → focus on Recall / Sensitivity
- If false alarms are costly → focus on Precision
- If both matter → use F1 Score

---

## 24. Practical ML Workflow

1. Understand the business problem
2. Understand the dataset
3. Identify the data type
4. Check whether the data is sequential or non-sequential
5. Check whether the data is labeled or unlabeled
6. Identify the target variable
7. Determine whether the target is numeric or categorical
8. Select the correct ML project type
9. Train the model
10. Learn patterns from the data
11. Make predictions
12. Compare actual and predicted results
13. Build a confusion matrix
14. Calculate evaluation metrics
15. Choose the metric based on business needs
16. Use the model for future predictions

---

## 25. One-Page Revision

### ML project identification
- Structured + Labeled + Numeric target → Regression
- Structured + Labeled + Categorical target → Classification
- Structured + Unlabeled → Clustering / Association Rules / Recommendation Systems
- Structured + Sequential + Labeled → Time Series Forecasting

### Classification flow
Actual vs Predicted
↓
TP / TN / FP / FN
↓
Confusion Matrix
↓
Accuracy
↓
Precision
↓
Recall
↓
F1 Score
↓
TPR / TNR
↓
FPR / FNR
↓
Sensitivity / Specificity

### Memory rule
- TRUE = Correct
- FALSE = Wrong
- POSITIVE = Model predicted Positive
- NEGATIVE = Model predicted Negative

---

## 26. Practice Plan

Take a classification dataset and calculate each of the following manually:

1. TP
2. TN
3. FP
4. FN
5. Confusion Matrix
6. Accuracy
7. Misclassification Rate
8. Precision
9. Recall
10. F1 Score
11. TPR
12. TNR
13. FPR
14. FNR
15. Sensitivity
16. Specificity

Then calculate the same values using Python.

### Goal
Manual answer = Python answer

### Best learning approach
Work through a single numeric example step by step. Once you understand one confusion matrix and one calculation, the formulas become much easier to remember.

---

## Quick Summary

- Regression predicts numbers
- Classification predicts categories
- Confusion matrix explains model mistakes
- Accuracy is not always enough
- Precision, Recall, and F1 are essential for classification evaluation
- The business problem decides which metric is most important

---

## Next Step

You have finished the ML introduction and classification basics.

Next: go to [math-for-ml.md](./math-for-ml.md) to understand the math behind ML models.

After that, continue with [interactive-math-learning.md](./interactive-math-learning.md) for guided practice and [math_practice.py](./math_practice.py) for examples.

This is the core idea behind classification and project identification in machine learning.

