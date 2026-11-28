# Machine Learning Evaluation and Generalization

A machine learning model is evaluated on data not used to fit its parameters. A train-validation-test split separates learning, model selection, and final assessment. Cross-validation can provide more stable estimates, but folds must respect time order or groups when these constraints exist.

For classification, accuracy is the fraction of correct predictions, precision is the share of predicted positives that are truly positive, and recall is the share of actual positives that the model identifies. F1 score is the harmonic mean of precision and recall. In imbalanced problems, precision and recall may be more informative than accuracy.

For regression, MAE averages absolute prediction errors, while RMSE takes the square root of the mean squared error and penalizes larger errors more strongly. Data leakage and unrepresentative test sets can cause overly optimistic results. Results should be compared against a simple baseline and documented with limitations.
