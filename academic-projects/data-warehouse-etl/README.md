# Data Warehouse, ETL & Predictive Analytics

**Academic team project | COMP 4522 — Advanced Databases | Mount Royal University**

A relational data engineering and analytics project that integrates four educational datasets, detects data-quality exceptions, and applies linear regression to estimate academic marks from historical effort hours.

The project demonstrates the full workflow from raw CSV files to a SQL-backed analytical dataset, an Excel exception report, exploratory visualizations, and predictive modelling.

## Project at a glance

| Metric | Result |
|---|---:|
| Source datasets | 4 |
| Source performance records | 209,610 |
| Joined analytical rows | 235,755 |
| Joined rows retained after validation | 235,747 |
| Rows excluded by numeric validation | 8 |
| Pearson correlation after cleaning | 0.9489 |
| Pooled model test MAE | 3.73 marks |
| Pooled model test RMSE | 4.73 marks |

**Evidence:** Source counts, join counts and correlations were independently reproduced from the supplied CSV files during portfolio preparation. Model metrics are from the saved assignment notebook. Joined rows are not necessarily distinct paper attempts; non-unique join keys explain why the analytical dataset is larger than its source. See [Results](RESULTS.md) for the reconciliation and limitations.

![ETL and analytics workflow](images/pipeline.png)

## Technical highlights

- Designed a four-table relational schema with composite primary keys, foreign keys and referential actions.
- Imported CSV data using SQL bulk-loading statements, normalizing identifiers, missing numeric fields and date formats.
- Used SQLAlchemy, PyMySQL and pandas to extract database tables into a Jupyter analytical workflow.
- Implemented validation for missing values, invalid ranges, duplicate identifiers and missing department references.
- Exported non-empty exception categories to a multi-sheet Excel workbook; retained source-level checks to detect duplicates hidden by the database load.
- Explored distributions, outliers and correlation using pandas, Matplotlib and Seaborn.
- Trained a pooled linear regression model and separate models using individual historical records, with a repeatable 80/20 split.

![Aggregated distribution of cleaned effort and marks](images/effort-marks.png)

## Engineering reflection

An important lesson from this project is that a technically successful SQL join does not guarantee an analytically valid grain. A follow-up audit reproduced 26,201 additional joined rows beyond the matched distinct performance records. This matters for sample weighting and model validation. The case study documents how a production-oriented redesign could address it without silently discarding legitimate records.

## Technology stack

| Area | Tools |
|---|---|
| Data storage / integration | SQL, MariaDB/MySQL-compatible database, CSV |
| Database access | SQLAlchemy, PyMySQL, python-dotenv |
| Analysis | Python, pandas, NumPy, Jupyter Notebook |
| Visualization | Matplotlib, Seaborn |
| Modelling | scikit-learn |
| Exception reporting | Excel workbook via pandas |

## Documentation

- [Architecture](ARCHITECTURE.md) — schema, data lineage, join grain and design trade-offs
- [Methodology](METHODOLOGY.md) — loading, validation, exploration and modelling
- [Results](RESULTS.md) — verified metrics, exception counts and limitations
- [Audit instructions](tools/README.md) — optional, aggregate-only reproducibility script for authorized local copies of the source datasets

## Academic attribution and data access

Original team: **Adam Cole, Armendeep Grewal, Ochihai Omuha, and Jayden To**.

Completed as a collaborative assignment at Mount Royal University. This portfolio case study describes the team implementation; individual responsibilities are not assigned here. The retrospective join audit and refreshed visuals are portfolio additions.

The public showcase deliberately omits the original student and employee datasets, database credentials, row-level exception workbook and notebook outputs containing identifiers. This is a documentation and aggregate-results showcase, not a standalone deployment of the original assignment.
