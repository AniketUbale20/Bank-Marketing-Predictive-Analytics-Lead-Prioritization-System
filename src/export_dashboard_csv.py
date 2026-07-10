from pathlib import Path
import pandas as pd

# =========================================================
# PATH CONFIGURATION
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

OUTPUT_DIR = PROJECT_ROOT / "dashboard" / "data"

OUTPUT_PATH = OUTPUT_DIR / "bank_marketing_dashboard.csv"


# =========================================================
# LOAD DATA
# =========================================================

print("=" * 65)
print("EXPORTING DASHBOARD-READY CSV")
print("=" * 65)

if not CLEANED_DATA_PATH.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found:\n{CLEANED_DATA_PATH}"
    )

cleaned_df = pd.read_csv(CLEANED_DATA_PATH)

print(f"\nCleaned dataset loaded: {cleaned_df.shape}")


# =========================================================
# USE SCORED LEADS IF AVAILABLE
# =========================================================

if SCORED_LEADS_PATH.exists():

    scored_df = pd.read_csv(SCORED_LEADS_PATH)

    print(f"Scored leads loaded: {scored_df.shape}")

    # If scored leads already contains all cleaned columns,
    # use it directly as the dashboard source.
    cleaned_columns = set(cleaned_df.columns)
    scored_columns = set(scored_df.columns)

    if cleaned_columns.issubset(scored_columns):

        dashboard_df = scored_df.copy()

        print(
            "Scored leads already contains cleaned dataset columns."
        )

    elif len(cleaned_df) == len(scored_df):

        # Add only prediction-specific columns
        prediction_columns = [
            col
            for col in scored_df.columns
            if col not in cleaned_df.columns
        ]

        dashboard_df = pd.concat(
            [
                cleaned_df.reset_index(drop=True),
                scored_df[prediction_columns].reset_index(drop=True)
            ],
            axis=1
        )

        print(
            f"Added prediction columns: {prediction_columns}"
        )

    else:

        print(
            "\nWARNING:"
            "\nCleaned data and scored leads have different row counts."
            "\nUsing scored leads directly to avoid unsafe row-level merging."
        )

        dashboard_df = scored_df.copy()

else:

    print(
        "\nWARNING:"
        "\nscored_leads.csv was not found."
        "\nExporting cleaned dataset only."
    )

    dashboard_df = cleaned_df.copy()


# =========================================================
# CLEAN FOR BROWSER / DASHBOARD USE
# =========================================================

# Standardize column names
dashboard_df.columns = [
    str(col)
    .strip()
    .lower()
    .replace(".", "_")
    .replace(" ", "_")
    for col in dashboard_df.columns
]

# Remove accidental unnamed index columns
unnamed_columns = [
    col
    for col in dashboard_df.columns
    if col.startswith("unnamed")
]

if unnamed_columns:
    dashboard_df = dashboard_df.drop(
        columns=unnamed_columns
    )

# Replace infinite values
dashboard_df = dashboard_df.replace(
    [float("inf"), float("-inf")],
    pd.NA
)


# =========================================================
# VALIDATION
# =========================================================

print("\n" + "=" * 65)
print("DASHBOARD CSV VALIDATION")
print("=" * 65)

print(f"Final rows: {len(dashboard_df):,}")
print(f"Final columns: {len(dashboard_df.columns)}")
print(
    f"Missing values: "
    f"{dashboard_df.isna().sum().sum():,}"
)

print("\nColumns included:")

for column in dashboard_df.columns:
    print(f"  - {column}")


# =========================================================
# EXPORT
# =========================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

dashboard_df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8"
)

print("\n" + "=" * 65)
print("EXPORT SUCCESSFUL")
print("=" * 65)

print(f"\nDashboard CSV saved to:\n{OUTPUT_PATH}")

print(
    f"\nFinal shape: "
    f"{dashboard_df.shape[0]:,} rows × "
    f"{dashboard_df.shape[1]} columns"
)

print("\nCSV is ready for:")
print("- HTML/CSS/JavaScript dashboard")
print("- Chart.js")
print("- Papa Parse")
print("- Power BI")
print("- Tableau")
print("- AI dashboard builders")