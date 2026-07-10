from pathlib import Path
import shutil
import pandas as pd
import json

# =========================================================
# PROJECT PATHS
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CLEANED_DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "bank_marketing_cleaned.csv"
)

SCORED_LEADS_PATH = (
    PROJECT_ROOT
    / "data"
    / "predictions"
    / "scored_leads.csv"
)

METRICS_DIR = PROJECT_ROOT / "outputs" / "metrics"

OUTPUT_DIR = PROJECT_ROOT / "dashboard" / "data"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# =========================================================
# HELPER
# =========================================================

def print_header(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def validate_csv(path, expected_min_rows=1):
    if not path.exists():
        return False, f"File not found: {path}"

    try:
        df = pd.read_csv(path)

        if len(df) < expected_min_rows:
            return False, f"Unexpected row count: {len(df)}"

        return True, df

    except Exception as exc:
        return False, str(exc)


# =========================================================
# 1. EXPORT MAIN DASHBOARD DATASET
# =========================================================

print_header("1. EXPORTING MAIN DASHBOARD DATASET")

if not CLEANED_DATA_PATH.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found:\n{CLEANED_DATA_PATH}"
    )

if not SCORED_LEADS_PATH.exists():
    raise FileNotFoundError(
        f"Scored leads not found:\n{SCORED_LEADS_PATH}"
    )

cleaned_df = pd.read_csv(CLEANED_DATA_PATH)
scored_df = pd.read_csv(SCORED_LEADS_PATH)

print(f"Cleaned dataset: {cleaned_df.shape}")
print(f"Scored leads:    {scored_df.shape}")

if len(cleaned_df) != len(scored_df):
    raise ValueError(
        "Cleaned dataset and scored leads have different row counts. "
        "Unsafe row-level merge prevented."
    )

# Add only columns that do not already exist in cleaned data.
prediction_columns = [
    col
    for col in scored_df.columns
    if col not in cleaned_df.columns
]

print(f"Prediction columns detected: {prediction_columns}")

dashboard_df = pd.concat(
    [
        cleaned_df.reset_index(drop=True),
        scored_df[prediction_columns].reset_index(drop=True)
    ],
    axis=1
)

# Standardize column names.
dashboard_df.columns = [
    str(col)
    .strip()
    .lower()
    .replace(".", "_")
    .replace(" ", "_")
    for col in dashboard_df.columns
]

# Remove accidental unnamed columns.
unnamed_columns = [
    col
    for col in dashboard_df.columns
    if col.startswith("unnamed")
]

if unnamed_columns:
    dashboard_df = dashboard_df.drop(columns=unnamed_columns)

# Replace infinities safely.
dashboard_df = dashboard_df.replace(
    [float("inf"), float("-inf")],
    pd.NA
)

MAIN_OUTPUT = OUTPUT_DIR / "bank_marketing_dashboard.csv"

dashboard_df.to_csv(
    MAIN_OUTPUT,
    index=False,
    encoding="utf-8"
)

print(f"Exported: {MAIN_OUTPUT.name}")
print(
    f"Shape: {dashboard_df.shape[0]:,} rows × "
    f"{dashboard_df.shape[1]} columns"
)
print(
    f"Missing values: "
    f"{dashboard_df.isna().sum().sum():,}"
)


# =========================================================
# 2. EXPORT VERIFIED MODEL COMPARISON
# =========================================================

print_header("2. EXPORTING VERIFIED MODEL COMPARISON")

MODEL_SOURCE = METRICS_DIR / "model_comparison.csv"
MODEL_OUTPUT = OUTPUT_DIR / "model_comparison.csv"

if not MODEL_SOURCE.exists():
    raise FileNotFoundError(
        f"Verified model comparison file not found:\n{MODEL_SOURCE}"
    )

model_df = pd.read_csv(MODEL_SOURCE)

required_model_columns = {
    "model",
    "accuracy",
    "precision",
    "recall",
    "f1",
    "roc_auc",
    "pr_auc",
}

missing_model_columns = (
    required_model_columns - set(model_df.columns)
)

if missing_model_columns:
    raise ValueError(
        "model_comparison.csv is missing required columns: "
        f"{sorted(missing_model_columns)}"
    )

if len(model_df) != 3:
    print(
        f"WARNING: Expected 3 model rows, found {len(model_df)}."
    )

model_df.to_csv(
    MODEL_OUTPUT,
    index=False,
    encoding="utf-8"
)

print(f"Exported: {MODEL_OUTPUT.name}")
print("\nVerified model metrics:")
print(model_df.to_string(index=False))


# =========================================================
# 3. EXPORT VERIFIED CONFUSION MATRIX
# =========================================================

print_header("3. EXPORTING VERIFIED CONFUSION MATRIX")

CM_SOURCE = METRICS_DIR / "confusion_matrix.csv"
CM_OUTPUT = OUTPUT_DIR / "confusion_matrix.csv"

if not CM_SOURCE.exists():
    raise FileNotFoundError(
        f"Verified confusion matrix not found:\n{CM_SOURCE}"
    )

cm_df = pd.read_csv(CM_SOURCE)

if cm_df.empty:
    raise ValueError(
        "confusion_matrix.csv exists but is empty."
    )

cm_df.to_csv(
    CM_OUTPUT,
    index=False,
    encoding="utf-8"
)

print(f"Exported: {CM_OUTPUT.name}")
print("\nActual confusion matrix data:")
print(cm_df.to_string(index=False))


# =========================================================
# 4. EXPORT VERIFIED FEATURE IMPORTANCE
# =========================================================

print_header("4. EXPORTING VERIFIED FEATURE IMPORTANCE")

FI_SOURCE = METRICS_DIR / "feature_importance.csv"
FI_OUTPUT = OUTPUT_DIR / "feature_importance.csv"

if not FI_SOURCE.exists():
    raise FileNotFoundError(
        f"Verified feature importance file not found:\n{FI_SOURCE}"
    )

fi_df = pd.read_csv(FI_SOURCE)

if fi_df.empty:
    raise ValueError(
        "feature_importance.csv exists but is empty."
    )

fi_df.to_csv(
    FI_OUTPUT,
    index=False,
    encoding="utf-8"
)

print(f"Exported: {FI_OUTPUT.name}")
print(f"Feature rows: {len(fi_df):,}")


# =========================================================
# 5. OPTIONAL: COPY RUN SUMMARY IF AVAILABLE
# =========================================================

print_header("5. CHECKING OPTIONAL RUN SUMMARY")

RUN_SUMMARY_SOURCE = METRICS_DIR / "run_summary.json"
RUN_SUMMARY_OUTPUT = OUTPUT_DIR / "run_summary.json"

if RUN_SUMMARY_SOURCE.exists():

    with open(
        RUN_SUMMARY_SOURCE,
        "r",
        encoding="utf-8"
    ) as file:
        run_summary = json.load(file)

    with open(
        RUN_SUMMARY_OUTPUT,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            run_summary,
            file,
            indent=2,
            ensure_ascii=False,
            allow_nan=False
        )

    print(f"Exported: {RUN_SUMMARY_OUTPUT.name}")

else:
    print(
        "run_summary.json not found. "
        "Skipping optional file."
    )


# =========================================================
# FINAL PACKAGE VALIDATION
# =========================================================

print_header("FINAL DASHBOARD PACKAGE VALIDATION")

required_outputs = [
    MAIN_OUTPUT,
    MODEL_OUTPUT,
    CM_OUTPUT,
    FI_OUTPUT,
]

all_valid = True

for path in required_outputs:

    valid, result = validate_csv(path)

    if valid:
        print(
            f"[OK] {path.name:<32} "
            f"{result.shape[0]:>7,} rows × "
            f"{result.shape[1]} columns"
        )
    else:
        all_valid = False
        print(
            f"[FAILED] {path.name}: {result}"
        )


# =========================================================
# FINAL RESULT
# =========================================================

print_header("EXPORT RESULT")

if all_valid:

    print("SUCCESS: Complete dashboard data package is ready.")

    print(f"\nOutput folder:\n{OUTPUT_DIR}")

    print("\nRequired files:")

    for path in required_outputs:
        print(f"  - {path.name}")

    if RUN_SUMMARY_OUTPUT.exists():
        print(f"  - {RUN_SUMMARY_OUTPUT.name}")

    print(
        "\nThese files are ready for:"
        "\n- AI dashboard builders"
        "\n- HTML/CSS/JavaScript"
        "\n- Chart.js"
        "\n- Papa Parse"
        "\n- Power BI"
        "\n- Tableau"
    )

else:

    raise RuntimeError(
        "Dashboard package validation failed. "
        "Check the errors above."
    )