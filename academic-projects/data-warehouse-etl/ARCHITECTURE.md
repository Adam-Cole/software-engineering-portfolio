# Architecture

[Back to project](README.md)

## Data flow

![Data pipeline](images/pipeline.png)

The original implementation is a relational ETL and analytics pipeline, rather than a production dimensional warehouse with fact and dimension tables. Source CSVs are loaded into MariaDB/MySQL-compatible tables; SQL queries then create a joined analytical dataset. Python performs quality checks, additional transformation and modelling.

## Relational schema

The source schema uses the original column names, including the spelling of `Student_Counceling_Information` and `Semster_Name`.

| Table | Primary key | Other fields / references |
|---|---|---|
| `Department_Information` | `Department_ID, Department_Name` | `DOE` (date of establishment) |
| `Employee_Information` | `Employee_ID` | `DOB`, `DOJ`, `Department_ID` → department |
| `Student_Counceling_Information` | `Student_ID, Department_Choices, DOA` | `DOB`, `Department_Admission`; choices and admission reference department |
| `Student_Performance_Data` | `Student_ID, Paper_ID, Semster_Name` | `Paper_Name`, `Marks`, `Effort_Hours`; student ID references counseling |

```mermaid
flowchart LR
    E["Employee_Information"] -->|"Department_ID"| D["Department_Information"]
    C["Student_Counceling_Information"] -->|"Department_Choices / Department_Admission"| D
    P["Student_Performance_Data"] -->|"Student_ID"| C
```

Arrows show declared foreign-key references, not guaranteed one-to-one or one-to-many cardinalities. Employee data is loaded and explored, but is not used in the marks regression.

## Analytical extraction

The saved notebook selects:

```sql
SELECT
    sp.Student_ID,
    sp.Marks,
    sp.Effort_Hours,
    sci.Department_Admission AS Department_ID
FROM Student_Performance_Data AS sp
JOIN Student_Counceling_Information AS sci
    ON sp.Student_ID = sci.Student_ID
JOIN Department_Information AS di
    ON sci.Department_Admission = di.Department_ID;
```

The notebook renames the resulting department column to `Department`. The query uses inner joins, excluding unmatched source records. The intended grain is a performance observation, but joining on non-unique parts of composite primary keys can multiply the rows.

The portfolio re-audit demonstrated that this is not merely theoretical:

| Join stage | Rows |
|---|---:|
| Source performance rows | 209,610 |
| After counseling join | 219,346 |
| After department join | 235,755 |
| Distinct matched source performance rows | 209,554 |
| Additional joined rows beyond distinct matches | 26,201 |
| Source performance rows with no final match | 56 |

The counts reproduce the saved notebook using a pandas simulation of primary-key deduplication and the same join conditions; the SQL server was not rerun.

## Implementation choices and trade-offs

| Original design | Trade-off / proposed improvement |
|---|---|
| Composite department key permits preserving conflicting department names | Resolve department identity explicitly; use a unique canonical key or a separate conflict/staging table |
| Composite counseling key preserves repeated choices and dates | Determine an authoritative admission record at the appropriate grain before joining; model counseling history separately |
| Bulk-load directly into constrained tables | Retain a raw staging layer, record load warnings and rejected row counts, then promote validated records |
| Foreign-key checks disabled during student loads | Validate orphan records explicitly, quarantine unresolved references and re-enable checks |
| Two date formats tried in order | Define the source date format and flag ambiguous dates rather than silently interpreting them |
| SQL extraction and notebook transformations | Parameterize paths/configuration, move repeatable checks into testable modules and version the schema |

These are retrospective recommendations, not features claimed to have been implemented. The original script contains machine-specific file paths and database provisioning credentials; neither is included in this public case study.
