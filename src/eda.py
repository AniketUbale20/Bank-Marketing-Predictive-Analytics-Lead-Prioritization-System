"""
Exploratory Data Analysis - generates all required charts as PNG files from the actual cleaned data.
No numbers in this script or its output are invented; every figure is produced by pandas/matplotlib
directly from data/processed/bank_marketing_cleaned.csv.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

DATA = Path("data/processed/bank_marketing_cleaned.csv")
FIG_DIR = Path("outputs/figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.3


def subscription_rate_by(df, col, fname, title, rot=0):
    rates = df.groupby(col)["y"].apply(lambda s: (s == "yes").mean() * 100).sort_values(ascending=False)
    fig, ax = plt.subplots()
    rates.plot(kind="bar", ax=ax, color="#2E5EAA")
    ax.set_ylabel("Subscription rate (%)")
    ax.set_title(title)
    ax.set_xlabel(col)
    plt.xticks(rotation=rot, ha="right" if rot else "center")
    plt.tight_layout()
    fig.savefig(FIG_DIR / fname, dpi=110)
    plt.close(fig)
    return rates


def main():
    df = pd.read_csv(DATA)
    summary = {}

    # 1. Target distribution
    fig, ax = plt.subplots()
    df["y"].value_counts().plot(kind="bar", ax=ax, color=["#4C72B0", "#DD8452"])
    ax.set_title("Target Distribution: Term Deposit Subscription (y)")
    ax.set_ylabel("Count")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "01_target_distribution.png", dpi=110)
    plt.close(fig)
    summary["target_counts"] = df["y"].value_counts().to_dict()

    # 2. Overall subscription rate (pie)
    fig, ax = plt.subplots()
    df["y"].value_counts(normalize=True).mul(100).plot(kind="pie", autopct="%1.1f%%", ax=ax, colors=["#4C72B0", "#DD8452"])
    ax.set_ylabel("")
    ax.set_title("Overall Subscription Rate")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "02_subscription_rate_pie.png", dpi=110)
    plt.close(fig)

    # 3. Age distribution
    fig, ax = plt.subplots()
    df["age"].plot(kind="hist", bins=40, ax=ax, color="#55A868")
    ax.set_title("Age Distribution of Contacted Clients")
    ax.set_xlabel("Age")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "03_age_distribution.png", dpi=110)
    plt.close(fig)
    summary["age_mean"] = round(df["age"].mean(), 2)
    summary["age_median"] = df["age"].median()

    # 4. Subscription by job
    summary["by_job"] = subscription_rate_by(df, "job", "04_subscription_by_job.png",
                                              "Subscription Rate by Job", rot=45).to_dict()

    # 5. Subscription by education
    summary["by_education"] = subscription_rate_by(df, "education", "05_subscription_by_education.png",
                                                     "Subscription Rate by Education", rot=45).to_dict()

    # 6. Subscription by marital status
    summary["by_marital"] = subscription_rate_by(df, "marital", "06_subscription_by_marital.png",
                                                   "Subscription Rate by Marital Status").to_dict()

    # 7. Subscription by housing loan
    summary["by_housing"] = subscription_rate_by(df, "housing", "07_subscription_by_housing_loan.png",
                                                   "Subscription Rate by Housing Loan Status").to_dict()

    # 8. Subscription by personal loan
    summary["by_loan"] = subscription_rate_by(df, "loan", "08_subscription_by_personal_loan.png",
                                                "Subscription Rate by Personal Loan Status").to_dict()

    # 9. Subscription by contact type
    summary["by_contact"] = subscription_rate_by(df, "contact", "09_subscription_by_contact_type.png",
                                                   "Subscription Rate by Contact Type").to_dict()

    # 10. Subscription by month
    month_order = ["mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    rates_month = df.groupby("month")["y"].apply(lambda s: (s == "yes").mean() * 100)
    rates_month = rates_month.reindex([m for m in month_order if m in rates_month.index])
    fig, ax = plt.subplots()
    rates_month.plot(kind="bar", ax=ax, color="#2E5EAA")
    ax.set_title("Subscription Rate by Contact Month")
    ax.set_ylabel("Subscription rate (%)")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "10_subscription_by_month.png", dpi=110)
    plt.close(fig)
    summary["by_month"] = rates_month.to_dict()

    # 11. Subscription by day of week
    dow_order = ["mon", "tue", "wed", "thu", "fri"]
    rates_dow = df.groupby("day_of_week")["y"].apply(lambda s: (s == "yes").mean() * 100).reindex(dow_order)
    fig, ax = plt.subplots()
    rates_dow.plot(kind="bar", ax=ax, color="#2E5EAA")
    ax.set_title("Subscription Rate by Day of Week")
    ax.set_ylabel("Subscription rate (%)")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "11_subscription_by_day_of_week.png", dpi=110)
    plt.close(fig)
    summary["by_day_of_week"] = rates_dow.to_dict()

    # 12. Campaign contacts vs subscription
    df["campaign_capped"] = df["campaign"].clip(upper=10)
    fig, ax = plt.subplots()
    rates_camp = df.groupby("campaign_capped")["y"].apply(lambda s: (s == "yes").mean() * 100)
    rates_camp.plot(kind="bar", ax=ax, color="#C44E52")
    ax.set_title("Subscription Rate vs Number of Campaign Contacts (10 = 10+)")
    ax.set_xlabel("Number of contacts this campaign")
    ax.set_ylabel("Subscription rate (%)")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "12_campaign_contacts_vs_subscription.png", dpi=110)
    plt.close(fig)
    summary["by_campaign_contacts"] = rates_camp.to_dict()

    # 13. Previous campaign outcome vs subscription
    summary["by_poutcome"] = subscription_rate_by(df, "poutcome", "13_previous_outcome_vs_subscription.png",
                                                    "Subscription Rate by Previous Campaign Outcome").to_dict()

    # 14. Macroeconomic indicators vs subscription
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    macro_cols = ["emp_var_rate", "cons_price_idx", "cons_conf_idx", "euribor3m"]
    for ax, col in zip(axes.flatten(), macro_cols):
        df.boxplot(column=col, by="y", ax=ax)
        ax.set_title(col)
        ax.set_xlabel("Subscribed (y)")
    plt.suptitle("Macroeconomic Indicators vs Subscription Outcome")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "14_macro_indicators_vs_subscription.png", dpi=110)
    plt.close(fig)
    summary["macro_means_by_y"] = df.groupby("y")[macro_cols].mean().to_dict()

    # correlation heatmap (numeric features, excluding duration for the "production view")
    import numpy as np
    numeric_df = df[["age", "campaign", "pdays", "previous",
                      "emp_var_rate", "cons_price_idx", "cons_conf_idx", "euribor3m", "nr_employed"]]
    corr = numeric_df.corr()
    fig, ax = plt.subplots(figsize=(8, 7))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.columns)))
    ax.set_yticklabels(corr.columns)
    for i in range(len(corr.columns)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f"{corr.iloc[i,j]:.2f}", ha="center", va="center", fontsize=7)
    fig.colorbar(im)
    ax.set_title("Correlation Matrix — Numeric Features (duration excluded)")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "15_correlation_heatmap.png", dpi=110)
    plt.close(fig)

    # Write EDA report
    lines = ["# EDA Report\n", f"Dataset: `data/processed/bank_marketing_cleaned.csv`, shape {df.shape}\n"]
    lines.append(f"\n## Target distribution\n{summary['target_counts']}\n")
    lines.append(f"\n## Age\nMean: {summary['age_mean']}, Median: {summary['age_median']}\n")
    lines.append(f"\n## Subscription rate by job (%)\n{summary['by_job']}\n")
    lines.append(f"\n## Subscription rate by education (%)\n{summary['by_education']}\n")
    lines.append(f"\n## Subscription rate by marital status (%)\n{summary['by_marital']}\n")
    lines.append(f"\n## Subscription rate by housing loan (%)\n{summary['by_housing']}\n")
    lines.append(f"\n## Subscription rate by personal loan (%)\n{summary['by_loan']}\n")
    lines.append(f"\n## Subscription rate by contact type (%)\n{summary['by_contact']}\n")
    lines.append(f"\n## Subscription rate by month (%)\n{summary['by_month']}\n")
    lines.append(f"\n## Subscription rate by day of week (%)\n{summary['by_day_of_week']}\n")
    lines.append(f"\n## Subscription rate by campaign contact count (%)\n{summary['by_campaign_contacts']}\n")
    lines.append(f"\n## Subscription rate by previous campaign outcome (%)\n{summary['by_poutcome']}\n")
    lines.append(f"\n## Macro indicator means by outcome\n{summary['macro_means_by_y']}\n")
    lines.append("\n## Figures generated (outputs/figures/)\n")
    for f in sorted(FIG_DIR.glob("*.png")):
        lines.append(f"- {f.name}")

    Path("reports").mkdir(exist_ok=True)
    with open("reports/EDA_Report.md", "w") as f:
        f.write("\n".join(lines))

    print(f"EDA complete. {len(list(FIG_DIR.glob('*.png')))} figures written to {FIG_DIR}")
    for k in ["by_job", "by_month", "by_poutcome", "by_contact"]:
        print(k, "->", summary[k])


if __name__ == "__main__":
    main()
