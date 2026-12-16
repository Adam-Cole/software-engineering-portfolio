# Results and Analysis

## Fresh holdout benchmark

The following results were generated from the supplied labelled dataset using the original split and contact policy. All models are untuned. Classification metrics use the 0.30 threshold; contact counts and profit additionally require positive expected utility.

| Model | Accuracy | Recall | Specificity | F1 | ROC AUC | Contacts | Simulated profit |
|---|---:|---:|---:|---:|---:|---:|---:|
| KNN | 83.87% | 34.12% | 90.47% | 0.331 | 0.668 | 535 | $15,568.48 |
| Logistic Regression | 88.93% | 21.49% | 97.87% | 0.312 | 0.744 | 212 | $15,505.92 |
| Decision Tree | 82.60% | 31.76% | 89.34% | 0.299 | 0.606 | 690 | $15,314.04 |
| Random Forest | 85.58% | 39.79% | 91.66% | 0.393 | 0.754 | 534 | $25,181.92 |

![Model profit](charts/model-profit.png)

## Baselines

- Contact nobody: $0.
- Contact everyone: $-8,347.76 across 7,235 holdout records, using the original CallAll function.
- Always predict unsuccessful: approximately 88.3% accuracy across the full dataset, with zero positive recall.

## Interpretation

Random forest produced the highest observed simulated profit among the four untuned models. Logistic regression had the highest accuracy but lower profit. This illustrates the distinction between classification performance and financial decision quality. These holdout comparisons are descriptive, not an independent confirmation of a model selected using these same results.

## Limitations and future work

- The historical approximately $18,259 result is not reproduced or verified by this untuned benchmark.
- Profit-based selection currently tunes using accuracy; implement a custom financial scorer with fold-aligned balances and tune the threshold within training validation.
- Evaluate calibration and uncertainty, and reserve a fresh final test set after model selection.
- Validate feature availability at contact time, temporal leakage, subgroup fairness and campaign assumptions.
- Persist feature schema and dependency versions; validate inference inputs and parameterize input paths.
- Synthetic records are useful for smoke testing but cannot establish predictive performance.
- Only load trusted pickle files. No production deployment, actual revenue or causal campaign lift is established.
