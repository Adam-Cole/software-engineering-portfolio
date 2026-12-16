# Results & Engineering Evaluation

[Back to project](README.md)

## Source data and validation

| CSV | Source rows |
|---|---:|
| Department information | 47 |
| Employee information | 1,000 |
| Student counseling information | 4,000 |
| Student performance data | 209,610 |

**Source:** Independently counted from the supplied CSV files.

The department CSV contained two identical rows (one redundant record). The employee CSV contained four rows sharing duplicate employee IDs (two excess rows). The counseling CSV contained eight rows sharing duplicate composite keys (four excess rows). These source findings illustrate why reconciliation must start before loading.

### Exception workbook

| Check | Flagged rows |
|---|---:|
| Duplicate department IDs (loaded table) | 8 |
| Invalid department establishment dates | 1 |
| Missing department values | 2 |
| Raw department full-row duplicates | 2 |
| Raw department duplicate IDs | 10 |
| Raw department duplicate names | 2 |
| Invalid admission department reference | 1 |
| Marks outside 0–100 | 5 |
| Negative effort hours | 1 |
| Missing performance values | 3 |

![Exception counts by validation rule](images/exceptions.png)

The supplied exception workbook contains 10 non-empty worksheets, matching the notebook's saved counts. Other notebook checks returned zero exceptions. These counts overlap; for example, the same department record may fail more than one check. They are not the number of unique bad records.

## Analytical dataset

| Measure | Before cleaning | After cleaning |
|---|---:|---:|
| Joined rows | 235,755 | 235,747 |
| Marks: minimum / maximum | −100 / 999 | 19 / 100 |
| Effort hours: minimum / maximum | −3 / 257 | 2 / 257 |
| Pearson correlation | 0.942960 | 0.948856 |

Eight joined rows were excluded (0.00339%). The portfolio audit independently reproduced both row counts, numeric ranges and correlations. The written assignment report lists 219,290 joined rows; the notebook and fresh CSV-based audit both yield 235,755, so this showcase uses the reconciled result. The original SQL server was not rerun.

![Density of cleaned joined observations with original regression line](images/effort-marks.png)

The plot shows aggregate counts of observations in the central range, not individual student records. The original regression line is overlaid using saved coefficients. The 257-hour observation is retained in the model dataset but is outside the displayed range.

## Pooled linear regression

| Metric | Saved notebook result |
|---|---:|
| Intercept | 20.2641 |
| Slope | 6.1013 |
| R² (entire analytical dataset) | 0.900 |
| Test MAE | 3.73 marks |
| Test MSE | 22.40 marks² |
| Test RMSE | 4.73 marks |
| Predicted mark at 10 hours | 81.28 / 100 |

The model estimates an increase of approximately 6.10 marks per additional hour within the fitted relationship. This is an association, not evidence that increasing study time alone causes the corresponding increase in marks. Linear predictions are unbounded; the original notebook even contains predictions exceeding 100, so deployment would require examination of model specification and valid prediction ranges.

## Individual model examples

The original notebook evaluated three students separately. Identifiers have been removed.

| Example | Historical joined rows | Prediction at 10h | Test R² | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|---:|
| A | 55 | 82.09 | 0.963 | 2.39 | 3.06 |
| B | 112 | 81.98 | 0.942 | 3.38 | 4.21 |
| C | 55 | 82.23 | 0.916 | 4.18 | 5.03 |

These examples demonstrate the individualized model workflow, not proof that individualized models generally outperform the pooled model. The holdouts are small and not directly comparable with the pooled test set. The minimum-three-record safeguard also does not guarantee an adequate test set for R².

## Key engineering finding: join cardinality

![Join row reconciliation](images/join-reconciliation.png)

The independent audit reconstructed the joins with the supplied CSVs after deduplicating the declared composite keys:

- 209,554 distinct source performance rows matched the final join.
- 26,201 extra joined rows arise because of non-unique keys in the joined tables.
- 56 source performance rows had no final match.
- The total analytical result is 235,755 joined rows.

As a consequence, some paper attempts contribute more than once to the modelling dataset. A row-level random split may put repeated observations or records from the same student in both train and test sets, inflating apparent performance. The model metrics accurately describe the original saved notebook run but should **not** be presented as validated performance for unseen students or future courses.

## Next steps for a production-oriented pipeline

1. Establish a canonical department identity and one authoritative admission mapping per performance observation.
2. Introduce staging tables and reconcile source, accepted, rejected and unmatched counts on every load.
3. Enforce data-quality and referential-integrity checks before promotion to analytical tables.
4. Compare outlier-sensitive and robust models; use baseline and residual analysis.
5. Evaluate unseen-student performance with grouped splitting, or future-term prediction with chronological splitting. Fit and evaluate after resolving join grain.
6. Parameterize ETL configuration, add automated quality tests and maintain a reproducible environment.

These are recommendations, not results of the original assignment.

## Evidence and scope

- Original SQL script: schema, bulk loads and join-related constraints.
- Original Jupyter notebook (saved outputs): validation rules, joined counts, coefficients and model metrics.
- Original Excel exception workbook: counts of the ten non-empty sheets.
- Four supplied CSVs: independent row-count, primary-key, join and correlation audit.
- Original assignment report: narrative context and reported load warnings.

All visualizations and documentation were prepared retrospectively for the portfolio. Raw student/employee records, credentials and identifying notebook output are not distributed.
