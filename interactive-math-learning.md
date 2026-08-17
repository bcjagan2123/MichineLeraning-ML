# Maths Interactive Learning for AI/ML

## Maths navigation

- [Home](./README.md)
- [Maths for AI/ML](./math-for-ml.md)
- [Maths Python Practice](./math_practice.py)
- [Maths AI/ML Interview Prep](./ai-ml-interview-prep.md)

This is the friendly, interactive guide for AI/ML math.

It focuses on short explanations, tiny examples, quick questions, and easy practice.

## How to use this file

1. Read one section.
2. Try the tiny example.
3. Think about the real use case.
4. Answer the quick question.
5. Try it in code or explain it yourself.

This helps you learn the idea, not just the formula.

---

## 1. How to learn maths for AI/ML

This path works best:

1. Learn the concept in plain language.
2. Understand the intuition behind it.
3. See a small example.
4. Connect it to a real AI system.
5. Practice a little in code.

That is the easiest way to build confidence and keep the idea clear.

---

## 2. Linear Algebra: The math of data

### Concept
Linear algebra helps us work with data as numbers in rows and columns.

### Intuition
Each example in a dataset is like a vector — a list of numbers. A matrix is a table of many such rows.

### Example
```python
student_1 = [18, 70, 160]
student_2 = [20, 75, 170]
```

These might be age, weight, and height.

### Why this matters
ML uses vectors and matrices for:
- recommendation systems
- neural network inputs
- image and text data

### Quick question
What is a vector? What is a matrix?

### Practice
```python
A = [1, 2, 3]
B = [4, 5, 6]

dot_product = sum(a * b for a, b in zip(A, B))
print(dot_product)
```

Answer: 32.

---

## 3. Statistics: Understanding data

### Concept
Statistics helps us describe data and understand how it behaves.

### Intuition
We want to know the center of the data, how spread out it is, and whether something is unusual.

### Key terms
- Mean = average
- Variance = how spread out values are
- Standard deviation = the typical amount values differ from the mean

### Example
```python
values = [2, 4, 6, 8, 10]
mean = sum(values) / len(values)
print(mean)
```

That prints 6.0.

---

## 4. Probability: Dealing with uncertainty

### Concept
Probability tells us how likely an event is.

### Intuition
AI systems often estimate a chance instead of giving a definite answer.

### Example
```python
probability = 8 / 10
print(probability)
```

That prints 0.8.

---

## 5. Calculus: Understanding change

### Concept
Calculus shows how a value changes when another value changes.

### Intuition
If a model makes a mistake, calculus tells us how that error changes when we change a parameter.

### Example
If y = x^2, then the derivative is:

```text
dy/dx = 2x
```

### Why this matters
This idea is used when a model learns:
- adjusting weights
- reducing error
- making predictions better

---

(Remaining content unchanged)
