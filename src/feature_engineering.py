"""
Feature engineering on the cleaned dataset. Produces data/processed/bank_marketing_featured.csv.
All engineered features are deterministic transformations of existing real columns - nothing invented.
`duration` is retained in this file for benchmark/leakage-analysis purposes only; it is dropped
explicitly in the modeling script before training the production model.
The month-derived `is_high_conversion_month` flag is intentionally not created because its categories
were selected using full-dataset target outcomes, which would introduce leakage into a production
lead-prioritization model; the original `month` categorical feature remains available.
"""
import pandas as pd
from pathlib import Path

IN_PATH = Path("data/processed/bank_marketing_cleaned.csv")
OUT_PATH = Path("data/processed/bank_marketing_featured.csv")


def main():
    df = pd.read_csv(IN_PATH)
    log = []

    # 1. was_contacted_before: derived from documented pdays sentinel (999 = never contacted)
    df["was_contacted_before"] = (df["pdays"] != 999).astype(int)
    log.append("was_contacted_before: 1 if pdays != 999 (i.e., client had a prior contact), else 0")

    # 2. pdays_capped: cap at 30 for clients that were contacted before (999 sentinel excluded from scale)
    df["pdays_capped"] = df["pdays"].apply(lambda x: x if x != 999 else -1)
    log.append("pdays_capped: pdays value, with the 999 'never contacted' sentinel remapped to -1")

    # 3. age_group: standard bucketing
    bins = [17, 25, 35, 45, 55, 65, 100]
    labels = ["18-25", "26-35", "36-45", "46-55", "56-65", "65+"]
    df["age_group"] = pd.cut(df["age"], bins=bins, labels=labels)
    log.append(f"age_group: bucketed age into {labels}")

    # 4. campaign_capped: cap extreme outlier contact counts at 10 for modeling stability
    df["campaign_capped"] = df["campaign"].clip(upper=10)
    log.append("campaign_capped: campaign contact count capped at 10 to reduce outlier influence")

    # 5. Leakage-safe month handling: keep the original `month` categorical feature for modeling/EDA,
    #    but do not create a month-based target-derived flag that would leak information from the full dataset.
    log.append("is_high_conversion_month: intentionally not created for production modeling because it used full-dataset target outcomes; original month feature retained")

    # 6. had_previous_success: from poutcome
    df["had_previous_success"] = (df["poutcome"] == "success").astype(int)
    log.append("had_previous_success: 1 if poutcome == 'success'")

    # 7. economic_stress_index: simple composite of standardized macro indicators (documented formula, not a black box)
    macro = ["emp_var_rate", "cons_price_idx", "cons_conf_idx", "euribor3m"]
    z = (df[macro] - df[macro].mean()) / df[macro].std()
    df["economic_stress_index"] = z.mean(axis=1)
    log.append("economic_stress_index: mean of z-scored [emp_var_rate, cons_price_idx, cons_conf_idx, euribor3m]")

    df.to_csv(OUT_PATH, index=False)
    log.append(f"Featured dataset saved to {OUT_PATH} — shape {df.shape}")

    with open("reports/Feature_Engineering_Log.md", "w") as f:
        f.write("# Feature Engineering Log\n\n")
        for line in log:
            f.write(f"- {line}\n")

    print("\n".join(log))


if __name__ == "__main__":
    main()
