# Maths for AI/ML

## Easy Reading Flow

Read this file in this sequence:
1. Data as vectors and matrices
2. Statistics and data spread
3. Probability and uncertainty
4. Calculus and change
5. Optimization and model learning

This sequence matches how ML actually works: first understand the data, then understand uncertainty, then improve the model.

## Maths navigation

- [Home](./README.md)
- [Maths Interactive Learning](./interactive-math-learning.md)
- [Maths Python Practice](./math_practice.py)
- [Maths AI/ML Interview Prep](./ai-ml-interview-prep.md)

This guide explains the small set of math ideas that matter most in machine learning.

You do not need advanced math to begin. You only need a few key ideas and a strong intuition for how they connect to real ML problems.

---

## How to use this guide

1. Read the idea in plain English.
2. Look at one small example.
3. Connect it to a real ML problem.
4. Try the Python snippet.
5. Explain the concept back in your own words.

This makes the math easier to remember and easier to use.

---

## Why math matters in machine learning

Machine learning is about finding patterns in data and improving predictions.

Math helps us:
- describe the data clearly
- measure the difference between good and bad predictions
- improve a model step by step
- understand why a model works or fails

You do not need to master every formula at once. Start with the main ideas.

---

## 1. Linear Algebra: working with data

Linear algebra is the math of vectors and matrices. In ML, data is often stored as rows and columns.

### What is a vector?
A vector is a list of numbers.

Example:

```python
student = [18, 70, 160]
# age, weight, height
```

This can represent one person or one sample.

### What is a matrix?
A matrix is a table of numbers.

```python
dataset = [
    [18, 70, 160],
    [20, 75, 170],
    [22, 80, 175]
]
```

This is a mini dataset with three samples.

### Why vectors matter
A vector lets us treat many values as one object. This makes it easier to compute with data.

### Dot product
The dot product multiplies matching values and adds the results.

```python
A = [1, 2, 3]
B = [4, 5, 6]

result = sum(a * b for a, b in zip(A, B))
print(result)  # 32
```

### Intuition
If two vectors point in similar directions, their dot product is larger.

This is useful in ML for:
- recommendation systems
- similarity checks
- model computations

---

## 2. Statistics: understanding data

Statistics helps us summarize and describe data.

### Mean
The mean is the average.

```python
values = [2, 4, 6, 8, 10]
mean = sum(values) / len(values)
print(mean)  # 6.0
```

### Variance
Variance measures how spread out values are from the mean.

```text
variance = sum((x - mean) ** 2 for x in values) / n
```

### Standard deviation
Standard deviation is the square root of variance.

```python
import math

values = [2, 4, 6, 8, 10]
mean = sum(values) / len(values)
variance = sum((x - mean) ** 2 for x in values) / len(values)
std_dev = math.sqrt(variance)
print(std_dev)
```

### Why this matters in ML
Statistics helps us answer:
- Is the data noisy?
- Are the values clustered or scattered?
- Are there outliers?

### Example
- Store A sales: [100, 102, 101, 103]
- Store B sales: [10, 200, 20, 190]

Store B has much higher variance, so its sales are less stable.

---

## 3. Probability: dealing with uncertainty

Probability tells us how likely something is to happen.

### Simple example
If 8 out of 10 emails are spam:

```python
probability_spam = 8 / 10
print(probability_spam)  # 0.8
```

This means there is an 80% chance the email is spam.

### Why it matters in ML
Many ML models output probabilities instead of only a yes/no answer.

Example:
- 80% chance of spam
- 20% chance of not spam

### Bayes' theorem
Bayes' theorem updates probabilities when new evidence appears.

```text
P(A|B) = P(B|A) * P(A) / P(B)
```

This is used in:
- Naive Bayes
- medical diagnosis
- spam filtering
- document classification

---

## 4. Calculus: understanding change

Calculus studies how values change.

### Derivative
The derivative tells us how a function changes with respect to a variable.

For example:

```text
y = x^2

dy/dx = 2x
```

### Intuition
If a model makes an error, calculus tells us how to reduce that error by changing the model parameters.

### Gradient
The gradient is a collection of derivatives. It tells us the direction in which the function increases most quickly.

In ML, we often want to move in the opposite direction to reduce error.

---

## 5. Optimization: making the model better

Optimization is the process of reducing error.

### Loss function
A loss function measures how wrong the predictions are.

Common example: Mean Squared Error (MSE)

```text
MSE = (1/n) * sum((y_true - y_pred)^2)
```

This tells us how far predictions are from the actual values.

### Gradient descent
Gradient descent updates the model little by little to reduce error.

```python
learning_rate = 0.1
w = 5.0

def error(w):
    return (w - 3) ** 2

for _ in range(5):
    gradient = 2 * (w - 3)
    w = w - learning_rate * gradient
    print(w, error(w))
```

This is like walking downhill toward the lowest error.

### Why it matters
Training an ML model is mostly about reducing loss over many iterations.

---

## 6. Geometry and decision boundaries

ML often uses simple geometry to separate different classes.

### Line equation
```text
y = mx + c
```

Where:
- m = slope
- c = intercept

### Decision boundary
A decision boundary separates data into classes.

Examples:
- spam vs. not spam
- fraud vs. normal
- cat vs. dog

Better boundaries usually mean better classification.

---

## 7. Common ML problems and the math behind them

### Spam detection
Uses probability, statistics, and optimization.

### Recommendation systems
Uses vectors and similarity measures.

### Fraud detection
Uses probability and outlier detection.

### Weather prediction
Uses statistics and probability to estimate future outcomes.

### Price prediction
Uses linear models, loss functions, and optimization.

---

## 8. Core idea to remember

The most important ML math ideas are:
- vectors and matrices
- means and variance
- probability
- gradients and derivatives
- optimization and loss

These are not random formulas. They are tools for measuring, improving, and understanding data-driven decisions.

---

## 9. Best way to learn

The easiest method is:

1. Learn the idea in plain English
2. Study one example
3. Connect it to a real use case
4. Try the Python code
5. Explain it in your own words

This is the fastest and most reliable way to build ML intuition.

---

## 10. Next steps

- Use [interactive-math-learning.md](./interactive-math-learning.md) for guided practice
- Use [math_practice.py](./math_practice.py) for code examples
- Use [ai-ml-interview-prep.md](./ai-ml-interview-prep.md) for revision and interview practice

The best learning path is simple: understand the concept, practice it, and explain it clearly.

---

## Next Step

You have completed the core math ideas used in ML.

Next: go to [interactive-math-learning.md](./interactive-math-learning.md) for guided practice.

Then try the examples in [math_practice.py](./math_practice.py) and revise with [ai-ml-interview-prep.md](./ai-ml-interview-prep.md).
