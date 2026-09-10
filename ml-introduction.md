# Machine Learning — Introduction and Classification

Machine learning (ML) is a field of computer science in which systems learn patterns from data and use those patterns to make predictions or decisions without being explicitly programmed for each case.

## Quick Reading Guide

Start here in this order:
1. What is machine learning?
2. Supervised vs. unsupervised learning
3. Train and test split
4. scikit-learn basics
5. Business problem identification
6. Regression and classification
7. Metrics and evaluation

This makes the topic easier to learn because the concepts build step by step.

---

## 1. What is Machine Learning?

Machine Learning is the process of finding useful patterns in historical data and using them to make predictions on new or unseen data.

### Simple flow

```mermaid
graph TD
    A["📊 Historical Data"] --> B["🔍 Find Patterns"]
    B --> C["🤖 Train ML Model"]
    C --> D["📈 Evaluate Model"]
    D --> E["🎯 Predict Future Results"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
```

### Example
- Spam detection in email
- Loan approval prediction
- Fraud detection in banking
- Sales forecasting

### Key idea
If a task is too complex to write rule-based logic for, but historical data is available, ML can help learn the pattern automatically.

---

## 2. Types of Machine Learning

Machine learning is broadly divided into two main categories: supervised learning and unsupervised learning.

```mermaid
graph TD
    ML["🤖 Machine Learning"]
    ML --> SL["Supervised Learning<br/>(Labeled Data)"]
    ML --> UL["Unsupervised Learning<br/>(Unlabeled Data)"]
    
    SL --> REG["Regression<br/>Predict Numbers"]
    SL --> CLASS["Classification<br/>Predict Categories"]
    
    UL --> CLUST["Clustering<br/>Group Similar Data"]
    UL --> DR["Dimensionality Reduction<br/>Reduce Features"]
    
    style ML fill:#667eea,stroke:#333,stroke-width:3px,color:#fff
    style SL fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style UL fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style REG fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style CLASS fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style CLUST fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style DR fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
```

### 1) Supervised Learning
Supervised learning is a type of ML where the model learns from labeled data.

- The dataset contains input features and the correct output/target.
- The model is trained on examples where the answer is already known.
- It learns the relationship between inputs and outputs.
- After training, it can predict the output for new data.

#### Examples
- Predict house price from area, location, and number of rooms
- Predict whether an email is spam or not
- Detect whether a customer will default on a loan

#### Common supervised tasks
- Regression: predict a numeric value
- Classification: predict a category or class

#### Simple idea
The model is trained with a teacher because the correct answer is available.

### 2) Unsupervised Learning
Unsupervised learning is a type of ML where the model learns from data that has no labels or target output.

- The data does not include the correct answer.
- The model tries to find hidden structures, patterns, or groups in the data.
- It discovers useful information without being told what to look for.

#### Examples
- Group customers into similar buying behavior
- Find abnormal transactions that may be fraud
- Segment users for a marketing campaign

#### Common unsupervised tasks
- Clustering: group similar data points together
- Association rules: find relationships between items
- Dimensionality reduction: reduce number of features while preserving important information

#### Simple idea
The model explores the data and finds patterns by itself, without labeled answers.

### Quick comparison
- Supervised learning = learns with labels
- Unsupervised learning = finds patterns without labels

### Basic rule
- If the data has a target/output → supervised learning
- If the data has no target/output → unsupervised learning

---

## 3. Train and Test Split

Before training a model, we usually divide the dataset into two parts:

```mermaid
graph LR
    A["📊 Full Dataset<br/>1000 Records"]
    A --> B["80% Training Data<br/>800 Records"]
    A --> C["20% Testing Data<br/>200 Records"]
    
    B --> D["🤖 Model Learning<br/>Pattern Recognition"]
    D --> E["📈 Evaluation"]
    C --> E
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

### Training data
The model learns patterns from this data.

- Used to fit or train the model
- Contains known examples with labels
- Helps the model understand relationships in the data

### Testing data
The model is evaluated on this data after training.

- Used to check how well the model performs on unseen data
- Helps estimate real-world performance
- Prevents the model from simply memorizing the training data

### Common split
A typical split is:
- 80% training data
- 20% testing data

Example:
- Train on 800 records
- Test on 200 records

### Why it is important
If we use the same data for training and testing, the model may look good on paper but fail on new data.

This is called overfitting.

### Simple idea
- Train on one part
- Test on a different part
- Then check performance

### Example
Suppose we want to predict house prices.
- Train the model using past house data
- Test the model on new houses not used during training
- Compare predicted prices with actual prices

---

## 4. More about scikit-learn

scikit-learn is one of the most popular Python libraries for machine learning.

### Why it is useful
- Free software machine learning library
- Supports classification, regression, and clustering algorithms
- Works efficiently with NumPy and SciPy
- Has great documentation and many examples
- Easy to implement in real ML projects

### Typical ML workflow in scikit-learn
1. Data preprocessing
2. Train/Test split
3. Algorithm setup
4. Model fitting
5. Prediction
6. Evaluation
7. Model export

### Simple idea
scikit-learn helps you build ML models quickly using clean Python code.

It is widely used for:
- Classification problems
- Regression problems
- Clustering problems
- Feature engineering and testing

---

## 5. First Step: Understand the Business Problem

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

## 6. How to Identify an ML Project

Use this step-by-step decision process.

```mermaid
graph TD
    A["Start: Understand Data"] --> B["Is Data Structured?"]
    B -->|Yes| C["Is Data Sequential?"]
    B -->|No| D["❌ Unstructured<br/>Text/Image/Video"]
    C -->|No| E["Do Labels Exist?"]
    C -->|Yes| F["🔔 Time Series<br/>Forecasting"]
    E -->|Yes| G["What is Target Type?"]
    E -->|No| H["📦 Clustering/<br/>Recommendation"]
    G -->|Numeric| I["🔢 Regression"]
    G -->|Categorical| J["📂 Classification"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style G fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style H fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style I fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style J fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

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

## 7. Six Major ML Project Types

```mermaid
graph TD
    ML["🤖 ML Project Types"]
    ML --> REG["1️⃣ Regression<br/>Predict Numbers"]
    ML --> CLASS["2️⃣ Classification<br/>Predict Categories"]
    ML --> CLUST["3️⃣ Clustering<br/>Group Similar Items"]
    ML --> ASSOC["4️⃣ Association Rules<br/>Find Relationships"]
    ML --> REC["5️⃣ Recommendation<br/>Suggest Items"]
    ML --> TS["6️⃣ Time Series<br/>Forecast Trends"]
    
    REG --> REG_EX["📍 House Price<br/>Temperature<br/>Sales Forecast"]
    CLASS --> CLASS_EX["📍 Loan Approval<br/>Email Spam<br/>Disease Detection"]
    CLUST --> CLUST_EX["📍 Customer Segments<br/>User Groups<br/>Anomaly Detection"]
    ASSOC --> ASSOC_EX["📍 Market Basket<br/>Bread & Butter<br/>Co-purchases"]
    REC --> REC_EX["📍 Movie Suggestions<br/>Product Recommendations<br/>Content Feeds"]
    TS --> TS_EX["📍 Stock Prices<br/>Weather Patterns<br/>Traffic Flow"]
    
    style ML fill:#667eea,stroke:#333,stroke-width:3px,color:#fff
    style REG fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style CLASS fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style CLUST fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style ASSOC fill:#fa709a,stroke:#333,stroke-width:2px,color:#fff
    style REC fill:#feca57,stroke:#333,stroke-width:2px,color:#333
    style TS fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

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

## 8. Labeled vs. Unlabeled Data

```mermaid
graph LR
    A["📊 Dataset"] --> B["Labeled Data"]
    A --> C["Unlabeled Data"]
    
    B --> B1["✅ Has Target/Output"]
    B --> B2["📌 Supervised Learning"]
    B --> B3["🎯 Classification<br/>Regression"]
    
    C --> C1["❌ No Target/Output"]
    C --> C2["🔍 Unsupervised Learning"]
    C --> C3["🔗 Clustering<br/>Dimensionality Reduction"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style B1 fill:#87ceeb,stroke:#333,stroke-width:1px
    style B2 fill:#87ceeb,stroke:#333,stroke-width:1px
    style B3 fill:#87ceeb,stroke:#333,stroke-width:1px
    style C1 fill:#ffc0cb,stroke:#333,stroke-width:1px
    style C2 fill:#ffc0cb,stroke:#333,stroke-width:1px
    style C3 fill:#ffc0cb,stroke:#333,stroke-width:1px
```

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

## 9. Regression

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

## 10. Classification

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

## 11. Classification — Loan Example (Worked Example)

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

## 12. Classification Model Evaluation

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

## 13. TP, TN, FP, FN — Most Important Terms

```mermaid
graph LR
    A["Prediction Result"] --> B["TRUE<br/>Correct"]
    A --> C["FALSE<br/>Wrong"]
    
    B --> TP["✅ TP<br/>True Positive"]
    B --> TN["✅ TN<br/>True Negative"]
    C --> FP["❌ FP<br/>False Positive"]
    C --> FN["❌ FN<br/>False Negative"]
    
    TP --> TP_EX["Predicted: Positive<br/>Actual: Positive"]
    TN --> TN_EX["Predicted: Negative<br/>Actual: Negative"]
    FP --> FP_EX["Predicted: Positive<br/>Actual: Negative"]
    FN --> FN_EX["Predicted: Negative<br/>Actual: Positive"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
    style TP fill:#87ceeb,stroke:#333,stroke-width:1px
    style TN fill:#87ceeb,stroke:#333,stroke-width:1px
    style FP fill:#ffc0cb,stroke:#333,stroke-width:1px
    style FN fill:#ffc0cb,stroke:#333,stroke-width:1px
```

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

## 14. Confusion Matrix

```mermaid
graph TD
    A["Confusion Matrix<br/>Actual vs Predicted"]
    
    A --> B["Actual Positive"]
    A --> C["Actual Negative"]
    
    B --> TP["TP - True Positive<br/>Correct Detection"]
    B --> FN["FN - False Negative<br/>Missed Detection"]
    
    C --> FP["FP - False Positive<br/>Wrong Alarm"]
    C --> TN["TN - True Negative<br/>Correct Rejection"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style TP fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style FN fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
    style FP fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
    style TN fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
```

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

## 15. Accuracy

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

## 16. Misclassification Rate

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

## 17. Precision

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

## 18. Recall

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

## 19. Precision vs Recall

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

## 20. TPR, TNR, Sensitivity, and Specificity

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

## 21. False Positive Rate (FPR)

### Formula
FPR = FP / (FP + TN)

Also:
FPR = 1 - TNR

### Interpretation
This measures how often the model incorrectly predicts Positive when the true class is Negative.

---

## 22. False Negative Rate (FNR)

### Formula
FNR = FN / (FN + TP)

### Interpretation
This measures how often the model incorrectly predicts Negative when the true class is Positive.

---

## 23. F1 Score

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

## 24. Balanced vs. Imbalanced Data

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

## 25. Complete Classification Metric Cheat Sheet

```mermaid
graph TD
    CM["🎯 Classification Metrics<br/>From Confusion Matrix"]
    
    CM --> ACC["Accuracy<br/>(TP+TN)/(All)"]
    CM --> PREC["Precision<br/>TP/(TP+FP)"]
    CM --> REC["Recall<br/>TP/(TP+FN)"]
    CM --> F1["F1 Score<br/>2×(Prec×Rec)/(Prec+Rec)"]
    
    CM --> TPR["True Positive Rate<br/>TPR = Recall"]
    CM --> TNR["True Negative Rate<br/>TN/(TN+FP)"]
    CM --> FPR["False Positive Rate<br/>FP/(FP+TN)"]
    CM --> FNR["False Negative Rate<br/>FN/(FN+TP)"]
    
    PREC --> PREC_DESC["Quality of Positive<br/>Predictions"]
    REC --> REC_DESC["Coverage of Positive<br/>Cases"]
    F1 --> F1_DESC["Balance of Precision<br/>& Recall"]
    
    TPR --> TPR_DESC["Sensitivity"]
    TNR --> TNR_DESC["Specificity"]
    
    style CM fill:#667eea,stroke:#333,stroke-width:3px,color:#fff
    style ACC fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style PREC fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style REC fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style F1 fill:#fa709a,stroke:#333,stroke-width:2px,color:#fff
    style TPR fill:#feca57,stroke:#333,stroke-width:2px,color:#333
    style TNR fill:#feca57,stroke:#333,stroke-width:2px,color:#333
    style FPR fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
    style FNR fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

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

## 26. Business Problem Determines the Metric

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

## 27. Practical ML Workflow

```mermaid
graph TD
    A["1️⃣ Business Problem"] --> B["2️⃣ Understand Data"]
    B --> C["3️⃣ Data Type Check<br/>Structured?"]
    C --> D["4️⃣ Sequential Check?"]
    D --> E["5️⃣ Labels Check?"]
    E --> F["6️⃣ Target Type?"]
    F --> G["7️⃣ Select ML Type<br/>Regression/Classification/etc"]
    G --> H["8️⃣ Split Data<br/>80% Train / 20% Test"]
    H --> I["9️⃣ Train Model<br/>Learn Patterns"]
    I --> J["🔟 Make Predictions"]
    J --> K["1️⃣1️⃣ Evaluate<br/>Confusion Matrix"]
    K --> L["1️⃣2️⃣ Calculate Metrics<br/>Accuracy/Precision/Recall/F1"]
    L --> M["1️⃣3️⃣ Choose Metric<br/>Based on Business Needs"]
    M --> N["1️⃣4️⃣ Deploy & Monitor<br/>Real-World Predictions"]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style G fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style H fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style I fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style J fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style K fill:#fa709a,stroke:#333,stroke-width:2px,color:#fff
    style L fill:#fa709a,stroke:#333,stroke-width:2px,color:#fff
    style M fill:#feca57,stroke:#333,stroke-width:2px,color:#333
    style N fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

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

## 28. One-Page Revision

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

## 29. Practice Plan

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

```mermaid
graph TD
    A["Machine Learning<br/>Learn from Data"]
    
    A --> B["Regression<br/>Predict Numbers<br/>🔢"]
    A --> C["Classification<br/>Predict Categories<br/>📂"]
    A --> D["Unsupervised<br/>Find Patterns<br/>🔍"]
    
    B --> B1["Use When:<br/>Target = Numeric<br/>House Price, Temperature"]
    C --> C1["Use When:<br/>Target = Category<br/>Yes/No, Spam/Not Spam"]
    D --> D1["Use When:<br/>No Target Label<br/>Clustering, Segmentation"]
    
    B1 --> E["✅ Process:<br/>1. Get Labeled Data<br/>2. Train Model<br/>3. Evaluate Performance<br/>4. Make Predictions"]
    C1 --> E
    D1 --> E
    
    E --> F["📊 Evaluation:<br/>Classification = Confusion Matrix<br/>Regression = MSE/RMSE<br/>Unsupervised = Silhouette Score"]
    
    F --> G["🎯 Deploy &<br/>Use for Predictions"]
    
    style A fill:#667eea,stroke:#333,stroke-width:3px,color:#fff
    style B fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#fa709a,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#feca57,stroke:#333,stroke-width:2px,color:#333
    style G fill:#ff6b6b,stroke:#333,stroke-width:2px,color:#fff
```

- **Regression** predicts numbers
- **Classification** predicts categories
- **Confusion matrix** explains model mistakes
- **Accuracy** is not always enough
- **Precision, Recall, and F1** are essential for classification evaluation
- **The business problem** decides which metric is most important

---

## Next Step

You have finished the ML introduction and classification basics.

Next: go to [math-for-ml.md](./math-for-ml.md) to understand the math behind ML models.

After that, continue with [interactive-math-learning.md](./interactive-math-learning.md) for guided practice and [math_practice.py](./math_practice.py) for examples.

This is the core idea behind classification and project identification in machine learning.

