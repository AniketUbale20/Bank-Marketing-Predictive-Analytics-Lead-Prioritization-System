"""
Cleans the validated raw dataset. Raw file is never modified - all output goes to data/processed/.
Every transformation is logged with an actual before/after row count.
"""
import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/bank-additional-full.csv")
OUT_CSV = Path("data/processed/bank_marketing_cleaned.csv")
LOG_PATH = Path("reports/EDA_Report.md")  # cleaning summary gets appended into EDA report later


def main():
    df = pd.read_csv(RAW_PATH, sep=";")
    log = []
    log.append(f"Rows loaded from raw file: {len(df)}")

    # 1. Remove exact duplicate rows
    n_before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    n_after = len(df)
    log.append(f"Duplicate rows removed: {n_before - n_after} (from {n_before} to {n_after})")

    # 2. Standardize column names (dots -> underscores for downstream code convenience)
    df.columns = [c.replace(".", "_") for c in df.columns]
    log.append("Column names standardized: '.' replaced with '_' (e.g. emp.var.rate -> emp_var_rate)")

    # 3. Confirm no NaNs (dataset uses 'unknown' string instead)
    n_nan = df.isnull().sum().sum()
    log.append(f"NaN values found post-cleaning: {n_nan}")

    # 4. Type checks - ensure numeric columns are numeric
    numeric_cols = ["age", "duration", "campaign", "pdays", "previous",
                     "emp_var_rate", "cons_price_idx", "cons_conf_idx", "euribor3m", "nr_employed"]
    for c in numeric_cols:
        df[c] = pd.to_numeric(df[c], errors="raise")
    log.append(f"Confirmed numeric dtype for: {numeric_cols}")

    # 5. pdays sentinel value documentation (999 = client not previously contacted)
    n_never_contacted = int((df["pdays"] == 999).sum())
    log.append(f"'pdays' == 999 (never previously contacted) rows: {n_never_contacted} "
               f"({100*n_never_contacted/len(df):.2f}% of data) — this is a documented UCI sentinel value, not a data error")

    # 6. Save cleaned data
    df.to_csv(OUT_CSV, index=False)
    log.append(f"Cleaned dataset saved to {OUT_CSV} — final shape {df.shape}")

    Path("reports").mkdir(exist_ok=True)
    with open("reports/Data_Cleaning_Log.md", "w") as f:
        f.write("# Data Cleaning Log\n\n")
        for line in log:
            f.write(f"- {line}\n")

    print("\n".join(log))


if __name__ == "__main__":
    main()
