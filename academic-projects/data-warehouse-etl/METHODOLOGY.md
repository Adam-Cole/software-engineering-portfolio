# Methodology

[Back to project](README.md)

## 1. Extract and load

Four CSV files describe departments, employees, student counseling and student performance. The SQL script defines the relational tables, then bulk-loads the CSVs using `LOAD DATA LOCAL INFILE`. The script skips header rows, trims selected IDs, tries month-first and day-first date conversions, and maps selected empty fields to SQL NULL.

The notebook connects to the database through SQLAlchemy and PyMySQL using environment variables, reads each table into pandas, then executes the analytical query described in [Architecture](ARCHITECTURE.md).

The assignment report records 10 load warnings. The original database session was not rerun as part of the showcase.

## 2. Data validation and exception reporting

The original notebook organizes exceptions by table and validation rule. Each check returns a DataFrame containing offending rows. Non-empty results are exported to separate sheets in an Excel workbook.

| Dataset | Implemented checks |
|---|---|
| Department | Duplicate IDs/names, establishment year before 1900, missing values |
| Raw department CSV | Normalized duplicate full keys, IDs, names; comparison against loaded keys |
| Counseling | Missing admissions; admissions not found in department table |
| Performance | Marks outside 0–100; negative effort hours; duplicate student/paper combinations; missing values |

The raw department duplicate check is important because a database may suppress duplicate primary-key rows before an analytical query can find them. Duplicate counts flag all participating rows, not only the second occurrence. Checks can overlap and must not be added up as unique invalid records.

The original workbook contains row-level details and is excluded from this showcase. The [Results](RESULTS.md) page contains its aggregate exception counts.

## 3. Analytical data cleaning

The modelling dataset retains joined rows with:

- Marks in the inclusive range 0–100.
- Effort hours greater than or equal to zero.
- Non-missing marks and effort hours.

The saved notebook retained 235,747 of 235,755 joined observations. This is numeric validation, not full referential or grain correction. Department conflicts and multiple counseling rows are still a limitation.

## 4. Exploratory data analysis

The original notebook uses descriptive statistics, scatterplots, an effort-hours box plot, marks density and a Pearson correlation heatmap.

An interquartile-range (IQR) check identified one effort-hours outlier at 257 hours. Because it passed the implemented non-negative rule, the team retained it rather than silently deleting it. A chart with restricted axes made the central distribution easier to examine. A production implementation should investigate whether the record is genuine and compare model sensitivity with and without it.

## 5. Predictive modelling

The pooled regression uses effort hours as the independent variable and marks as the dependent variable:

```text
Predicted marks = intercept + slope × effort hours
```

- Estimator: scikit-learn `LinearRegression`
- Train/test split: 80% / 20%, random state 42
- Pooled training rows: 188,597
- Pooled test rows: 47,150
- Metrics: mean absolute error (MAE), mean squared error (MSE), root mean squared error (RMSE)

A second workflow filters historical observations for a requested student, checks for at least three rows, fits a separate regression and estimates marks at a requested effort level. Individual test R² and error metrics are returned with predictions.

The pooled model's notebook R² is scored on the entire analytical dataset, not exclusively the test set. Individual model R² values are from their own holdout sets. Row-level random splits do not establish performance on unseen students or future terms, especially while duplicate join rows remain.

## 6. Portfolio verification

The supplemental [audit script](tools/audit.py) reads the authorized CSV files locally, deduplicates the three analytical tables by their declared keys, reproduces the joins with pandas, and calculates aggregate counts, valid ranges and correlations. It does not connect to MariaDB or export individual records. The original model is documented using saved notebook outputs; it was not retrained for this showcase.

The refreshed visualizations use aggregate data from the supplied materials. Full original notebooks and sensitive source data are not distributed.
