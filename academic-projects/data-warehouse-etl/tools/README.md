# Aggregate-only audit

This supplemental script was created during portfolio preparation to verify the historical notebook's reported join counts and correlations independently of the database server.

It requires an authorized local copy of all four original CSV files. Those files are not included. The script produces only aggregate JSON on standard output; it does not write records, identifiers or dates to a file.

## Usage

From the project directory:

```bash
python -m pip install -r tools/requirements.txt
python tools/audit.py /path/to/authorized/source-data
```

Use the original CSV filenames. The audit approximates the original database load by keeping the first row for each declared primary key and then joining on the same SQL keys. It is not a general MariaDB loader: it does not reproduce SQL string collation, date parsing, constraints or warning semantics. With the supplied assignment CSVs, the aggregate counts and correlations matched the saved notebook.

The script does not retrain the original regression models.

[Back to project](../README.md)
