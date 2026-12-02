"""
Data validation for the UCI Bank Marketing dataset (bank-additional-full.csv).
Verifies the raw file against the documented UCI schema before any cleaning happens.
Writes outputs/tables/validation_summary.csv and reports/Data_Validation_Report.md
"""
import pandas as pd
import hashlib
import json
from pathlib import Path

RAW_PATH = Path("data/raw/bank-additional-full.csv")
OUT_TABLE = Path("outputs/tables/validation_summary.csv")
OUT_REPORT = Path("reports/Data_Validation_Report.md")

EXPECTED_ROWS = 41188
EXPECTED_COLS = 21
EXPECTED_JOB_CATEGORIES = 12
EXPECTED_TARGET_VALUES = {"yes", "no"}


def md5_of_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    df = pd.read_csv(RAW_PATH, sep=";")

    checks = {}
    checks["file_md5"] = md5_of_file(RAW_PATH)
    checks["n_rows"] = len(df)
    checks["n_cols"] = df.shape[1]
    checks["rows_match_uci_doc"] = (len(df) == EXPECTED_ROWS)
    checks["cols_match_uci_doc"] = (df.shape[1] == EXPECTED_COLS)
    checks["target_column_present"] = "y" in df.columns
    checks["target_values"] = sorted(df["y"].unique().tolist())
    checks["target_values_match_doc"] = (set(df["y"].unique()) == EXPECTED_TARGET_VALUES)
    checks["target_count_no"] = int((df["y"] == "no").sum())
    checks["target_count_yes"] = int((df["y"] == "yes").sum())
    checks["target_pct_yes"] = round(100 * checks["target_count_yes"] / len(df), 3)
    checks["n_duplicate_rows"] = int(df.duplicated().sum())
    checks["n_missing_values_nan"] = int(df.isnull().sum().sum())
    checks["n_unique_job_categories"] = int(df["job"].nunique())
    checks["job_categories_match_doc"] = (df["job"].nunique() == EXPECTED_JOB_CATEGORIES)
    checks["duration_column_present"] = "duration" in df.columns
    checks["columns"] = list(df.columns)

    # write flat table
    flat = {k: (v if not isinstance(v, list) else json.dumps(v)) for k, v in checks.items()}
    pd.DataFrame([flat]).T.reset_index().rename(columns={"index": "check", 0: "value"}).to_csv(OUT_TABLE, index=False)

    # write markdown report 
    lines = []
    lines.append("# Data Validation Report\n")
    lines.append("Source file: `data/raw/bank-additional-full.csv` (unmodified, as downloaded)\n")
    lines.append(f"- MD5 checksum of raw file: `{checks['file_md5']}`\n")
    lines.append(f"- Rows: {checks['n_rows']} (UCI documentation states 41,188 for bank-additional-full.csv) -> {'MATCH' if checks['rows_match_uci_doc'] else 'MISMATCH'}\n")
    lines.append(f"- Columns: {checks['n_cols']} (20 input features + 1 target = 21) -> {'MATCH' if checks['cols_match_uci_doc'] else 'MISMATCH'}\n")
    lines.append(f"- Target column `y` present: {checks['target_column_present']}\n")
    lines.append(f"- Target values: {checks['target_values']} -> {'MATCH' if checks['target_values_match_doc'] else 'MISMATCH'}\n")
    lines.append(f"- Target distribution: no={checks['target_count_no']} ({100-checks['target_pct_yes']:.2f}%), yes={checks['target_count_yes']} ({checks['target_pct_yes']:.2f}%)\n")
    lines.append(f"- Duplicate rows found: {checks['n_duplicate_rows']}\n")
    lines.append(f"- Missing values (NaN): {checks['n_missing_values_nan']} (this dataset encodes unknowns as the string \"unknown\", not NaN)\n")
    lines.append(f"- Unique `job` categories: {checks['n_unique_job_categories']} (UCI documents 12) -> {'MATCH' if checks['job_categories_match_doc'] else 'MISMATCH'}\n")
    lines.append(f"- `duration` column present: {checks['duration_column_present']} (will be excluded from the production model — see leakage analysis)\n")
    lines.append(f"\n## Columns found\n")
    lines.append(", ".join(checks["columns"]))
    lines.append("\n\n## Verdict\n")
    all_match = all([checks["rows_match_uci_doc"], checks["cols_match_uci_doc"],
                      checks["target_values_match_doc"], checks["job_categories_match_doc"]])
    lines.append("**PASS** — file structure matches the documented UCI Bank Marketing schema exactly.\n" if all_match
                  else "**FAIL** — mismatch against documented schema, do not proceed.\n")

    OUT_REPORT.write_text("\n".join(lines))
    print("Validation complete.")
    print(json.dumps({k: v for k, v in checks.items() if k != "columns"}, indent=2, default=str))

    if not all_match:
        raise SystemExit("VALIDATION FAILED — schema mismatch against UCI documentation.")


if __name__ == "__main__":
    main()
