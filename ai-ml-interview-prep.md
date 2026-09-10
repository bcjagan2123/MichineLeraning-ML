# AI/ML Interview Prep

## Quick Revision Order

For interview reading, follow this order:
1. What is machine learning?
2. Supervised vs. unsupervised learning
3. Regression vs. classification
4. Features and labels
5. Overfitting and underfitting
6. Accuracy, precision, recall, F1 score
7. Confusion matrix and business metrics

This keeps the answers short, clear, and easy to remember.

## Maths navigation

- [Home](./README.md)
- [Maths for AI/ML](./math-for-ml.md)
- [Maths Interactive Learning](./interactive-math-learning.md)
- [Maths Python Practice](./math_practice.py)

This file helps you answer machine learning and math interview questions clearly and confidently.

The goal is simple:
- explain the idea in plain English
- connect it to ML
- give one short real-world example

---

## How to answer interview questions well

A strong answer usually follows this structure:

1. Define the concept simply
2. Explain why it matters
3. Give one short example

### Example answer pattern
**Question:** What is variance?

**Answer:** Variance measures how spread out the data is from the mean. In machine learning, it helps us understand whether the data is stable or noisy. For example, monthly sales that vary wildly from month to month have high variance, while steady sales have low variance.

---

## 1. What is machine learning?

**Simple answer:**
Machine learning is a way of teaching computers to learn patterns from data so they can make predictions on new data.

**Why it matters:**
Instead of writing fixed rules manually, the model finds patterns in examples and uses them to generalize.

**Example:**
Spam detection learns from email examples labeled as spam or not spam.

---

## 2. What is supervised learning?

**Simple answer:**
Supervised learning uses labeled data, where the correct answer is already known.

**Why it matters:**
The model learns from examples and tries to predict the correct output for new inputs.

**Example:**
Predicting whether a customer will default on a loan using past loan records.

---

## 3. What is unsupervised learning?

**Simple answer:**
Unsupervised learning works with data that does not have labels.

**Why it matters:**
The model tries to find hidden patterns or structure in the data.

**Example:**
Grouping customers into different segments based on purchasing behavior.

---

## 4. What is regression?

**Simple answer:**
Regression predicts a continuous numeric value.

**Why it matters:**
It is used when the output is a number, not a category.

**Example:**
Predicting house price, salary, or sales revenue.

---

## 5. What is classification?

**Simple answer:**
Classification predicts a category or class.

**Why it matters:**
It is used when the output is a label such as Yes/No, Spam/Not Spam, or Cat/Dog.

**Example:**
Predicting whether a loan application is approved or rejected.

---

## 6. What is a feature?

**Simple answer:**
A feature is an input variable used by the model.

**Why it matters:**
The model learns patterns from features to make predictions.

**Example:**
For loan prediction, features may include income, credit score, and employment status.

---

## 7. What is a label or target?

**Simple answer:**
A label is the output the model is trying to predict.

**Why it matters:**
The model learns the relationship between input features and the target.

**Example:**
For spam detection, the label is Spam or Not Spam.

---

## 8. What is overfitting?

**Simple answer:**
Overfitting happens when a model learns the training data too closely and performs poorly on new data.

**Why it matters:**
The model memorizes noise instead of learning general patterns.

**Example:**
A model memorizes one training set exactly but fails on new examples.

---

## 9. What is underfitting?

**Simple answer:**
Underfitting happens when the model is too simple to learn the underlying pattern.

**Why it matters:**
The model performs poorly on both training and test data.

**Example:**
Using a very basic model for a complex nonlinear problem.

---

## 10. What is accuracy?

**Simple answer:**
Accuracy measures how many predictions were correct overall.

**Formula:**
Accuracy = (TP + TN) / (TP + TN + FP + FN)

**Why it matters:**
It gives a quick view of overall performance.

**Example:**
If 90 out of 100 predictions are correct, the accuracy is 90%.

**Important note:**
Accuracy can be misleading when the classes are imbalanced.

---

## 11. What is precision?

**Simple answer:**
Precision tells us how many predicted positive cases were actually positive.

**Formula:**
Precision = TP / (TP + FP)

**Why it matters:**
It is useful when false positives are costly.

**Example:**
In spam detection, precision tells us how many emails marked as spam were truly spam.

---

## 12. What is recall?

**Simple answer:**
Recall tells us how many actual positive cases were correctly identified.

**Formula:**
Recall = TP / (TP + FN)

**Why it matters:**
It is useful when missing a positive case is costly.

**Example:**
In medical diagnosis, recall tells us how many sick patients were correctly identified.

---

## 13. What is F1 Score?

**Simple answer:**
F1 Score combines precision and recall into one number.

**Formula:**
F1 = 2 × (Precision × Recall) / (Precision + Recall)

**Why it matters:**
It gives a balanced view when both false positives and false negatives matter.

**Example:**
In fraud detection, F1 can be more informative than accuracy if the dataset is imbalanced.

---

## 14. What is the confusion matrix?

**Simple answer:**
A confusion matrix compares actual labels with predicted labels.

**Why it matters:**
It shows which types of mistakes the model is making.

**Example:**
A spam filter may have many false negatives if it misses spam emails.

---

## 15. What is the mean?

**Simple answer:**
The mean is the average value.

**Why it matters:**
It gives a central value for the dataset.

**Example:**
For [2, 4, 6, 8, 10], the mean is 6.

---

## 16. What is variance?

**Simple answer:**
Variance measures how spread out values are around the mean.

**Why it matters:**
It tells us whether the data is stable or noisy.

**Example:**
Sales data with large swings has high variance.

---

## 17. What is probability?

**Simple answer:**
Probability measures how likely an event is to happen.

**Why it matters:**
ML models often estimate probabilities instead of hard yes/no answers.

**Example:**
A recommendation engine may say there is a 75% chance that a user will click a product.

---

## 18. What is a gradient?

**Simple answer:**
A gradient is a vector of derivatives that shows the direction of the steepest increase.

**Why it matters:**
Models use gradients to update parameters and reduce error.

**Example:**
In gradient descent, the model moves opposite to the gradient to reduce loss.

---

## 19. What is optimization?

**Simple answer:**
Optimization is the process of adjusting model parameters to reduce error.

**Why it matters:**
This is how ML models learn from data.

**Example:**
Gradient descent updates weights repeatedly until the model becomes more accurate.

---

## 20. What is a decision boundary?

**Simple answer:**
A decision boundary is a line or curve that separates different classes.

**Why it matters:**
It helps the model decide which class a sample belongs to.

**Example:**
A classifier may draw a line separating spam and not spam email.

---

## 21. Very short final answer

If you need a one-line response in an interview, say:

"Machine learning learns patterns from data and uses them to make predictions. The most important ideas are supervised vs. unsupervised learning, regression vs. classification, and measuring model quality with metrics like accuracy, precision, recall, and F1 Score."

---

## Quick revision checklist

- What is ML?
- What is supervised learning?
- What is regression?
- What is classification?
- What is a feature?
- What is a label?
- What is a confusion matrix?
- What is precision?
- What is recall?
- What is F1 Score?
- Why is overfitting a problem?

If you can answer these clearly, you are already on a strong path.

---

## Next Step

You have completed the interview-focused revision for this learning path.

Where to go next:
- Return to [README.md](./README.md) for the full roadmap
- Review [ml-introduction.md](./ml-introduction.md) for conceptual refresh
- Revisit [math-for-ml.md](./math-for-ml.md) whenever you need the formulas explained again
