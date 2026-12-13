# Machine-Learning Workflow and First Regression

Machine learning uses data to fit a model that can make predictions or discover patterns. It is not a substitute for understanding the data-generating process.

## Main learning types
- Supervised learning: regression and classification with known targets.
- Unsupervised learning: clustering and dimensionality reduction without target labels.

## Responsible workflow
1. Define the task and intended use.
2. Inspect data provenance, representativeness, and possible bias.
3. Split into training, validation, and test sets before fitting.
4. Fit preprocessing steps using training data only.
5. Train a baseline model.
6. Evaluate with appropriate metrics.
7. Inspect errors and compare simple baselines.
8. Document limitations and monitor performance after deployment.

## Evaluation and cautions
Regression metrics include MAE, MSE, and R²; no single metric describes every failure mode. Data leakage occurs when information unavailable at prediction time influences training or evaluation. Random splitting may be inappropriate for time-dependent or spatially clustered data. Correlation is not causation. A classroom example is not an operational mine-planning model.
