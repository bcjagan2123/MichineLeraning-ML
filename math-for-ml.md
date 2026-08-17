<style>
@import url('https://fonts.googleapis.com/css2?family=Indie+Flower&display=swap');
.handwritten {
  font-family: 'Indie Flower', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, cursive;
  font-size: 1.05rem;
  line-height: 1.7;
  color: #000;
  background-color: #ffffff;
  max-width: 900px;
  padding: 1.25rem 1.5rem;
}
.handwritten h1, .handwritten h2 { margin-top: 0.6em; }
.handwritten hr { border: none; border-top: 1px dashed #ccc; margin: 1.25rem 0; }
</style>

<div class="handwritten">

# Maths for AI/ML

## Maths navigation

- [Home](./README.md)
- [Maths Interactive Learning](./interactive-math-learning.md)
- [Maths Python Practice](./math_practice.py)
- [Maths AI/ML Interview Prep](./ai-ml-interview-prep.md)

This is the core guide for the math behind AI and machine learning.

It explains the most useful ideas in a simple way so beginners can start with confidence.

## How to use this guide

1. Read the idea in plain English.
2. Look at one small example.
3. See how it connects to a real AI problem.
4. Try the short Python example.
5. Explain it in your own words.

This helps you learn the meaning, not just the formula.

---

## Why math is important for ML

Machine learning is about finding patterns in data. Math gives us the language to:

- describe data clearly
- compare examples fairly
- measure how well a model is doing
- improve the model step by step

You do not need advanced math to start. You need a few key ideas and the confidence to connect them to real problems.

---

## 1. Linear Algebra: representing data

Linear algebra is the math of vectors and matrices. In ML, we use it to represent data and make models work with many values at once.

### What is a vector?
A vector is a list of numbers.

Example:

```python
features = [170, 65, 1]  # height, weight, label
```

This can represent one sample, such as one person or one house.

### What is a matrix?
A matrix is a table of numbers.

Example:

```python
dataset = [
    [170, 65, 1],
    [180, 75, 0],
    [160, 55, 1],
]
```

This is a small dataset with three samples and three numbers per sample.

### Why vectors matter
Vectors let us treat many values as one object. That makes it easy to do calculations on whole examples at once.

### Dot product: a simple idea
The dot product multiplies matching values and adds them.

Example:

```python
A = [1, 2, 3]
B = [4, 5, 6]

dot = sum(a * b for a, b in zip(A, B))
print(dot)  # 32
```

This measures how much two vectors point in the same direction.

### Intuition
Imagine two users rating the same movies. If they give similar scores, the dot product is larger. If they disagree, the dot product is smaller.

### Why it matters in ML
- comparing user preferences
- computing predictions in linear models
- passing data through neural networks

---

## 2. Statistics: understanding data

Statistics helps us summarize data and see how it behaves.

### Mean: the average
The mean is the average value.

Example:

```python
values = [2, 4, 6, 8, 10]
mean = sum(values) / len(values)
print(mean)  # 6.0
```

The mean tells us the center of the data.

### Variance: how spread out the data is
Variance measures how far values are from the mean.

Formula:

```text
variance = sum((x - mean) ** 2 for x in values) / n
```

If the values are close to the mean, variance is small. If they are far apart, variance is large.

### Standard deviation: easy-to-read spread
Standard deviation is the square root of variance.

```python
import math

variance = sum((x - mean) ** 2 for x in values) / len(values)
std_dev = math.sqrt(variance)
print(std_dev)  # 2.828...
```

### Why these matter in ML
- find noisy or unstable data
- compare training and test data
- choose the right model behavior

### Real example
Compare two stores:

- Store A sales: [100, 102, 101, 103]
- Store B sales: [10, 200, 20, 190]

Store B has higher variance, which means its sales are much less stable.

---

## 3. Probability: dealing with uncertainty

Probability tells us how likely something is.

### Simple example
If 8 out of 10 emails are spam:

```python
probability_spam = 8 / 10
print(probability_spam)  # 0.8
```

This means the chance of spam is 80%.

### Why probability matters in ML
ML models often work with chances instead of yes/no answers.

For example, a spam filter might say:

- 80% chance spam
- 20% chance not spam

### Bayes' theorem: one useful idea
Bayes gives us a way to update probability when we get new evidence.

```text
P(A|B) = P(B|A) * P(A) / P(B)
```

This idea is used in Naive Bayes and many probabilistic models.

### Real AI example
A medical model might estimate:

- 70% chance of disease
- 30% chance of no disease

That is more useful than a simple yes/no answer.

---

## 4. Calculus: understanding change

Calculus helps us see how things change when we change one value.

### Derivative: slope of a curve
If y = x^2, then the derivative is:

```text
dy/dx = 2x
```

This tells us how fast y changes when x changes.

### Intuition
If a model makes a prediction, the derivative tells us how much the error changes when we adjust a weight.

### Gradient: many derivatives together
The gradient is a list of derivatives.

It tells us the direction of the steepest increase.

In learning, we use the gradient to move in the direction that reduces error.

---

## 5. Optimization: making the model better

Optimization is the process of improving the model by reducing error.

### Loss function: measure how wrong the model is
Mean squared error (MSE) is a common loss:

```text
MSE = (1/n) * sum((y_true - y_pred)^2)
```

It measures the average squared difference between true values and predictions.

### Gradient descent: learning by small steps
Gradient descent updates model parameters slowly using the gradient.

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

This is like walking downhill toward the lowest point of the error curve.

### Why it matters
Without optimization, a model cannot learn from data.

Most ML training is about reducing loss through repeated updates.

---

## 6. Geometry and decision boundaries

ML often uses simple geometry to separate groups.

### Line example
A line is:

```text
y = mx + c
```

Where:
- m = slope
- c = intercept

### Decision boundary
A decision boundary divides data into classes.

For example, a filter may separate:
- spam vs. not spam
- fraud vs. normal
- cats vs. dogs

Better boundaries usually mean better classification.

---

## 7. Everyday ML examples

### Spam detection
Uses probability, statistics, and optimization.

### Recommendation systems
Uses vectors and similarity measures like dot product.

### Fraud detection
Uses probability and outlier detection.

### Weather prediction
Uses statistics and probability to estimate likelihood.

### Price prediction
Uses linear models, loss functions, and optimization.

---

## 8. Start here and keep going

This guide gives you the core ideas for ML math:

- Linear algebra
- Statistics
- Probability
- Calculus
- Optimization
- Geometry

Next, use the other files in this repository:

- [interactive-math-learning.md](./interactive-math-learning.md) for step-by-step practice
- [math_practice.py](./math_practice.py) for simple Python examples
- [ai-ml-interview-prep.md](./ai-ml-interview-prep.md) for clear interview answers

The fastest way to learn is to read one concept, try the example, and then explain it in your own words.

</div>
