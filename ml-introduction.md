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

# Machine Learning — Introduction

Machine learning (ML) is a field of computer science that gives systems the ability to learn from data and make predictions or decisions without being explicitly programmed. ML models find patterns in data and generalize to new, unseen examples.

## Common Types

- **Supervised learning**: Learn a mapping from inputs to outputs using labeled data (e.g., classification, regression).
- **Unsupervised learning**: Discover structure in unlabeled data (e.g., clustering, dimensionality reduction).
- **Reinforcement learning**: Train agents to make sequential decisions by maximizing cumulative reward.

## Typical Workflow

1. Collect and clean data
2. Engineer features and split into train/validation/test
3. Choose a model and loss function
4. Train, tune hyperparameters, evaluate
5. Deploy and monitor

## Key Terms

- **Dataset**: A collection of examples used for training or evaluating models.
- **Feature**: An individual measurable property or attribute of an example.
- **Label / Target**: The ground-truth output the model should predict.
- **Model**: A parameterized function that maps inputs to predictions.
- **Training**: The process of optimizing model parameters on data.
- **Validation set**: Data used to tune hyperparameters and prevent overfitting.
- **Test set**: Held-out data used for final evaluation.
- **Overfitting**: When a model learns noise and performs poorly on new data.
- **Underfitting**: When a model is too simple to capture underlying patterns.
- **Generalization**: A model's performance on unseen data.
- **Cross-validation**: Technique to estimate model performance by splitting data multiple ways.
- **Hyperparameter**: A configuration parameter set before training (e.g., learning rate).
- **Loss function**: A metric the training process minimizes to improve predictions.
- **Optimizer**: Algorithm that updates model parameters (e.g., gradient descent, Adam).
- **Epoch / Batch**: An epoch is one pass through the training data; batches are subsets used per update.
- **Regularization**: Methods (L1/L2, dropout) to reduce overfitting.
- **Feature engineering**: Creating or transforming features to improve model performance.
- **Dimensionality reduction**: Techniques (PCA, t-SNE) to reduce feature count while preserving information.
- **Ensemble**: Combining multiple models to improve robustness and accuracy.
- **Precision / Recall / F1**: Metrics for classification performance (trade-offs between false positives/negatives).
- **ROC AUC**: Area under the ROC curve; measures ranking quality of predictions.

---

This file provides a concise welcome to ML and a compact glossary of key terms to reference while studying or building models.

</div>
