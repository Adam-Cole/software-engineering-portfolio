"""Retrospective aggregate-only audit; not part of the original assignment."""
import argparse
import json
from pathlib import Path
import pandas as pd

def audit(directory: Path):
    tables = {
        "department": pd.read_csv(directory / "Department_Information.csv"),
        "employee": pd.read_csv(directory / "Employee_Information.csv"),
        "counseling": pd.read_csv(directory / "Student_Counceling_Information.csv"),
        "performance": pd.read_csv(directory / "Student_Performance_Data.csv"),
    }
    keys = {
        "department": ["Department_ID", "Department_Name"],
        "employee": ["Employee ID"],
        "counseling": ["Student_ID", "Department_Choices", "DOA"],
        "performance": ["Student_ID", "Paper_ID", "Semster_Name"],
    }
    counts = {
        name: {
            "source_rows": len(frame),
            "duplicate_key_rows": int(frame.duplicated(keys[name], keep=False).sum()),
            "redundant_key_rows": int(frame.duplicated(keys[name]).sum()),
        } for name, frame in tables.items()
    }
    # Approximate the original load: use the first row for each declared key.
    department = tables["department"].drop_duplicates(keys["department"])
    counseling = tables["counseling"].drop_duplicates(keys["counseling"])
    performance = tables["performance"].drop_duplicates(keys["performance"])
    performance = performance.assign(_source_row=range(len(performance)))
    first = performance.merge(
        counseling[["Student_ID", "Department_Admission"]], on="Student_ID"
    )
    joined = first.merge(
        department[["Department_ID"]],
        left_on="Department_Admission", right_on="Department_ID",
    )
    valid = joined["Marks"].between(0, 100) & joined["Effort_Hours"].ge(0)
    cleaned = joined.loc[valid].copy()
    def numeric_summary(frame):
        return {
            "marks_range": [float(frame.Marks.min()), float(frame.Marks.max())],
            "effort_range": [float(frame.Effort_Hours.min()), float(frame.Effort_Hours.max())],
            "correlation": float(frame[["Marks", "Effort_Hours"]].corr().iloc[0, 1]),
        }
    matched = int(joined["_source_row"].nunique())
    result = {
        "source": counts,
        "join": {
            "after_counseling": len(first),
            "after_department": len(joined),
            "distinct_matched_performance_rows": matched,
            "extra_join_rows": len(joined) - matched,
            "unmatched_performance_rows": len(performance) - matched,
        },
        "validation": {
            "retained": len(cleaned),
            "excluded": int((~valid).sum()),
            "before": numeric_summary(joined),
            "after": numeric_summary(cleaned),
        },
    }
    return result, cleaned

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path, help="Directory containing authorized source CSVs")
    args = parser.parse_args()
    result, _ = audit(args.data_dir)
    print(json.dumps(result, indent=2))
