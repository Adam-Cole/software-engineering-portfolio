# Methodology

## Data and preprocessing

The labelled CSV contains 36,171 rows and 35 numeric or already encoded predictors, plus the binary `success` target. Features include age, balance, loan and housing indicators, occupation, education and campaign history. There are no missing values. The separate 1,000-row `test1.csv` has no target and is suitable for inference, not accuracy evaluation.

![Class distribution](charts/class-distribution.png)

## Training workflow

The active entry point in `main.py` uses an 80/20 stratified split (seed 42): 28,936 training and 7,235 test records. Model selection uses five-fold stratified cross-validation with shuffling and seed 42 on the training partition only. KNN and logistic regression use StandardScaler inside their pipelines; decision tree and random forest do not. Each fold fits a cloned estimator. Classification metrics use a 0.30 probability threshold.

```mermaid
flowchart TD
 A[Labelled CSV] --> B[Stratified split]
 B --> C[Training partition]
 B --> D[Holdout partition]
 C --> E[Five-fold model comparison]
 E --> F[Select model]
 F --> G[GridSearchCV]
 G --> H[Fit and save pipeline]
 H --> I[Holdout evaluation]
 D --> I
 H --> J[New customer inference]
 J --> K[Probability and utility]
 K --> L[CSV recommendations]
```

## Hyperparameter search

| Model | Search space |
|---|---|
| KNN | Neighbours 5, 10, 15; uniform or distance weights |
| Logistic regression | C 0.01, 0.1, 1, 10, 100; L2; lbfgs or liblinear |
| Decision tree | Depth 10, 20, unlimited; minimum split 2, 5, 10 |
| Random forest | Trees 50, 100, 150; depth 10, 20, unlimited; minimum split 2, 5, 10 |

GridSearchCV uses five folds. Profit and specificity selections fall back to accuracy for tuning; recall and F1 use their corresponding built-in scorers. These scorers use estimator predictions rather than the custom 0.30 threshold.

## Financial policy

Expected utility = p × 0.04 × balance − $10. Contact requires p >= 0.30 and utility > 0. For labelled evaluation, successful contacts earn 4% of balance minus $10; unsuccessful contacts lose $10. Uncontacted records contribute zero. The call-all baseline clips negative commissions to zero.

## Inference and synthetic data

`customer_contact_predictor.py` loads a trusted pickle model, reads `data/new_customers.csv`, removes the target if present and exports probability, expected utility and binary contact recommendation. It supports stored column metadata, although the active trainer saves only the pipeline. `random_dataset_generator.py` generates seeded, independently sampled features with one-hot categorical groups. It does not generate response labels or preserve real feature correlations.

## Benchmark protocol

The portfolio benchmark refits all four default pipelines on the same stratified training partition and evaluates each on the same holdout using the original profit function. It does not run grid search or select a production model. Random forest uses two workers for execution; other model parameters follow the active entry point. Environment: scikit-learn 1.8.0.
