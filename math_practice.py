"""Small practical math examples for machine learning beginners.

This file shows simple formulas used in ML in a beginner-friendly way.
"""

# 1. Mean (average)
def calculate_mean(values):
    if not values:
        return 0
    return sum(values) / len(values)

# 2. Variance
# It tells how spread out the data is from the mean.
def calculate_variance(values):
    if not values:
        return 0
    mean = calculate_mean(values)
    return sum((x - mean) ** 2 for x in values) / len(values)

# 3. Standard deviation
# Square root of variance
def calculate_std_dev(values):
    return calculate_variance(values) ** 0.5

# 4. Dot product
# Used in linear algebra and ML calculations.
def dot_product(a, b):
    if len(a) != len(b):
        raise ValueError("Both vectors must have the same length.")
    return sum(x * y for x, y in zip(a, b))

# 5. Simple linear function
# y = mx + c
# This represents a straight line used in linear regression.
def linear_function(x, slope, intercept):
    return slope * x + intercept

# 6. Mean squared error (MSE)
# Common loss function in ML.
def mean_squared_error(y_true, y_pred):
    if len(y_true) != len(y_pred):
        raise ValueError("Inputs must have the same length.")
    return sum((actual - predicted) ** 2 for actual, predicted in zip(y_true, y_pred)) / len(y_true)

# 7. Probability example
# Probability of a class or event.
def probability(event_successes, total_events):
    if total_events == 0:
        return 0
    return event_successes / total_events

# 8. Weighted average
# Useful in probability, scoring, and feature importance.
def weighted_average(values, weights):
    if len(values) != len(weights):
        raise ValueError("Values and weights must have the same length.")
    total_weight = sum(weights)
    if total_weight == 0:
        return 0
    return sum(value * weight for value, weight in zip(values, weights)) / total_weight

# 9. Sigmoid function
# Common in logistic regression and binary classification.
def sigmoid(z):
    return 1 / (1 + (2.718281828459045 ** (-z)))

# 10. Simple matrix-vector multiplication
# This helps understand how data flows through a model.
def matrix_vector_multiply(matrix, vector):
    if len(matrix[0]) != len(vector):
        raise ValueError("Matrix columns and vector length must match.")
    result = []
    for row in matrix:
        result.append(sum(r * v for r, v in zip(row, vector)))
    return result

# 11. Euclidean distance
# Used in KNN and clustering.
def euclidean_distance(point_a, point_b):
    if len(point_a) != len(point_b):
        raise ValueError("Points must have the same length.")
    return ((sum((a - b) ** 2 for a, b in zip(point_a, point_b))) ** 0.5)

# 12. Min-max normalization
# Rescales values between 0 and 1.
def min_max_normalize(values):
    if not values:
        return []
    minimum = min(values)
    maximum = max(values)
    if maximum == minimum:
        return [0.0 for _ in values]
    return [(value - minimum) / (maximum - minimum) for value in values]

# 13. Simple gradient descent step
# Helps understand how models update weights.
def gradient_descent_step(weight, learning_rate, gradient):
    return weight - learning_rate * gradient

# 14. Real-time recommendation-like similarity example
# This shows how similar two users/items can be compared.
def similarity_score(user_a, user_b):
    return dot_product(user_a, user_b) / (len(user_a) * 1.0)

# 15. Spam score example using probability
# Estimated chance based on suspicious word count.
def spam_probability(suspicious_words, total_words):
    return probability(suspicious_words, total_words)


if __name__ == "__main__":
    numbers = [2, 4, 6, 8, 10]
    print("Data:", numbers)
    print("Mean:", calculate_mean(numbers))
    print("Variance:", calculate_variance(numbers))
    print("Standard Deviation:", calculate_std_dev(numbers))

    vector_a = [1, 2, 3]
    vector_b = [4, 5, 6]
    print("Dot Product:", dot_product(vector_a, vector_b))

    x_value = 5
    print("Linear Function y = 2x + 3 at x = 5:", linear_function(x_value, 2, 3))

    actual = [1, 2, 3, 4]
    predicted = [1, 2, 4, 3]
    print("MSE:", mean_squared_error(actual, predicted))

    print("Probability of head in 3 heads out of 10 flips:", probability(3, 10))

    values = [10, 20, 30]
    weights = [1, 2, 1]
    print("Weighted average:", weighted_average(values, weights))

    print("Sigmoid of 0:", sigmoid(0))
    print("Sigmoid of 2:", sigmoid(2))

    matrix = [[1, 2], [3, 4]]
    vector = [5, 6]
    print("Matrix-vector multiplication:", matrix_vector_multiply(matrix, vector))

    p1 = [1, 2, 3]
    p2 = [4, 6, 8]
    print("Euclidean Distance:", euclidean_distance(p1, p2))

    scores = [10, 20, 30, 40]
    print("Normalized Scores:", min_max_normalize(scores))

    weight = 5.0
    learning_rate = 0.1
    gradient = 2 * (weight - 3)
    print("Gradient descent step:", gradient_descent_step(weight, learning_rate, gradient))

    user_1 = [1, 2, 3, 4]
    user_2 = [2, 3, 4, 5]
    print("User similarity score:", similarity_score(user_1, user_2))

    print("Spam probability estimate:", spam_probability(8, 10))

    print("Real-world note: probability, distance, optimization, and sigmoid-based classification are used in recommendation systems, spam filters, fraud detection, and binary classifiers.")
