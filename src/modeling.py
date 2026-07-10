"""
Leakage analysis + model training/comparison + scored leads.
Production model excludes `duration` (pre-call prediction objective).
A benchmark-only model WITH duration is also trained and reported separately,
purely to quantify and document the leakage effect (never used for lead scoring).
"""
import json
import joblib
import numpy as np
import pandas as pd
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                              roc_auc_score, average_precision_score, confusion_matrix,
                              roc_curve, precision_recall_curve)

try:
    from xgboost import XGBClassifier
    HAS_XGB = True
except ImportError:
    HAS_XGB = False

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RANDOM_STATE = 42
DATA_PATH = Path("data/processed/bank_marketing_featured.csv")
FIG_DIR = Path("outputs/figures")
METRICS_DIR = Path("outputs/metrics")
MODELS_DIR = Path("models")
PRED_DIR = Path("data/predictions")

# Production feature set: everything EXCEPT duration and leakage-prone target-derived month flags,
# with raw columns replaced by engineered versions where appropriate.
CATEGORICAL_FEATURES = ["job", "marital", "education", "default", "housing", "loan",
                         "contact", "month", "day_of_week", "poutcome", "age_group"]
NUMERIC_FEATURES = ["age", "campaign_capped", "pdays_capped", "previous",
                     "emp_var_rate", "cons_price_idx", "cons_conf_idx", "euribor3m", "nr_employed",
                     "was_contacted_before", "had_previous_success", "economic_stress_index"]

TARGET = "y"


def build_pipeline(model):
    """Preprocessing + model, fit only on training folds -> no train/test leakage."""
    preprocessor = ColumnTransformer(transformers=[
        ("num", StandardScaler(), NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ])
    return Pipeline(steps=[("preprocess", preprocessor), ("model", model)])


def evaluate(name, pipeline, X_test, y_test):
    y_pred = pipeline.predict(X_test)
    y_proba = pipeline.predict_proba(X_test)[:, 1]
    metrics = {
        "model": name,
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, pos_label=1),
        "recall": recall_score(y_test, y_pred, pos_label=1),
        "f1": f1_score(y_test, y_pred, pos_label=1),
        "roc_auc": roc_auc_score(y_test, y_proba),
        "pr_auc": average_precision_score(y_test, y_proba),
    }
    cm = confusion_matrix(y_test, y_pred)
    return metrics, cm, y_proba


def main():
    df = pd.read_csv(DATA_PATH)
    df["y_bin"] = (df["y"] == "yes").astype(int)

    # ---------------- LEAKAGE ANALYSIS ----------------
    # Quick correlation of duration with target, and a benchmark-only model WITH duration,
    # to concretely document why it is excluded from the production model.
    dur_corr = df["duration"].corr(df["y_bin"])

    X_full = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES + ["duration"]].copy()
    y_full = df["y_bin"].copy()
    X_train_f, X_test_f, y_train_f, y_test_f = train_test_split(
        X_full, y_full, test_size=0.2, random_state=RANDOM_STATE, stratify=y_full)

    bench_features_num = NUMERIC_FEATURES + ["duration"]
    bench_pre = ColumnTransformer(transformers=[
        ("num", StandardScaler(), bench_features_num),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ])
    bench_pipe = Pipeline([("preprocess", bench_pre),
                            ("model", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE))])
    bench_pipe.fit(X_train_f, y_train_f)
    bench_metrics, _, _ = evaluate("Logistic_Regression_WITH_duration_BENCHMARK_ONLY", bench_pipe, X_test_f, y_test_f)

    leakage_report = {
        "duration_correlation_with_target": round(float(dur_corr), 4),
        "benchmark_model_WITH_duration_roc_auc": round(bench_metrics["roc_auc"], 4),
        "benchmark_model_WITH_duration_f1": round(bench_metrics["f1"], 4),
        "conclusion": "duration is only known after a call completes and is therefore excluded from the production "
                       "model, which is restricted to pre-call information only.",
    }

    # ---------------- PRODUCTION MODELING (duration excluded) ----------------
    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES].copy()
    y = df["y_bin"].copy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)

    models = {
        "Logistic_Regression": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE),
        "Random_Forest": RandomForestClassifier(n_estimators=300, max_depth=12, class_weight="balanced",
                                                 random_state=RANDOM_STATE, n_jobs=-1),
    }
    if HAS_XGB:
        # scale_pos_weight approximates class balance handling for XGBoost
        n_neg = (y_train == 0).sum()
        n_pos = (y_train == 1).sum()
        models["XGBoost"] = XGBClassifier(
            n_estimators=300, max_depth=5, learning_rate=0.08,
            scale_pos_weight=n_neg / n_pos, eval_metric="logloss",
            random_state=RANDOM_STATE, n_jobs=-1)
    else:
        models["Gradient_Boosting"] = GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=RANDOM_STATE)

    all_metrics = []
    fitted = {}
    roc_curves = {}
    pr_curves = {}
    cms = {}

    for name, model in models.items():
        pipe = build_pipeline(model)
        pipe.fit(X_train, y_train)
        metrics, cm, y_proba = evaluate(name, pipe, X_test, y_test)
        all_metrics.append(metrics)
        fitted[name] = pipe
        cms[name] = cm
        fpr, tpr, _ = roc_curve(y_test, y_proba)
        roc_curves[name] = (fpr, tpr)
        prec, rec, _ = precision_recall_curve(y_test, y_proba)
        pr_curves[name] = (prec, rec)
        print(f"{name}: {metrics}")

    metrics_df = pd.DataFrame(all_metrics).sort_values("roc_auc", ascending=False).reset_index(drop=True)
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    metrics_df.to_csv(METRICS_DIR / "model_comparison.csv", index=False)

    best_model_name = metrics_df.iloc[0]["model"]
    best_pipe = fitted[best_model_name]

    # Confusion matrix for best model -> CSV
    best_cm = cms[best_model_name]
    cm_df = pd.DataFrame(best_cm, index=["actual_no", "actual_yes"], columns=["pred_no", "pred_yes"])
    cm_df.to_csv(METRICS_DIR / "confusion_matrix.csv")

    # ---------------- FEATURE IMPORTANCE ----------------
    preprocessor = best_pipe.named_steps["preprocess"]
    feature_names = list(preprocessor.get_feature_names_out())
    model_step = best_pipe.named_steps["model"]

    if hasattr(model_step, "feature_importances_"):
        importances = model_step.feature_importances_
    elif hasattr(model_step, "coef_"):
        importances = np.abs(model_step.coef_[0])
    else:
        importances = np.zeros(len(feature_names))

    fi_df = pd.DataFrame({"feature": feature_names, "importance": importances}).sort_values(
        "importance", ascending=False).head(20)
    fi_df.to_csv(METRICS_DIR / "feature_importance.csv", index=False)

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.barh(fi_df["feature"][::-1], fi_df["importance"][::-1], color="#2E5EAA")
    ax.set_title(f"Top 20 Feature Importances — {best_model_name}")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "16_feature_importance.png", dpi=110)
    plt.close(fig)

    # ---------------- COMPARISON PLOTS ----------------
    fig, ax = plt.subplots()
    for name, (fpr, tpr) in roc_curves.items():
        auc_val = [m["roc_auc"] for m in all_metrics if m["model"] == name][0]
        ax.plot(fpr, tpr, label=f"{name} (AUC={auc_val:.3f})")
    ax.plot([0, 1], [0, 1], "k--", alpha=0.4)
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("ROC Curves — Model Comparison (production models, duration excluded)")
    ax.legend()
    plt.tight_layout()
    fig.savefig(FIG_DIR / "17_roc_curves_comparison.png", dpi=110)
    plt.close(fig)

    fig, ax = plt.subplots()
    for name, (prec, rec) in pr_curves.items():
        pr_auc_val = [m["pr_auc"] for m in all_metrics if m["model"] == name][0]
        ax.plot(rec, prec, label=f"{name} (PR-AUC={pr_auc_val:.3f})")
    ax.set_xlabel("Recall")
    ax.set_ylabel("Precision")
    ax.set_title("Precision-Recall Curves — Model Comparison")
    ax.legend()
    plt.tight_layout()
    fig.savefig(FIG_DIR / "18_pr_curves_comparison.png", dpi=110)
    plt.close(fig)

    fig, ax = plt.subplots()
    im = ax.imshow(best_cm, cmap="Blues")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, str(best_cm[i, j]), ha="center", va="center",
                    color="white" if best_cm[i, j] > best_cm.max() / 2 else "black", fontsize=14)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Predicted No", "Predicted Yes"])
    ax.set_yticks([0, 1]); ax.set_yticklabels(["Actual No", "Actual Yes"])
    ax.set_title(f"Confusion Matrix — {best_model_name}")
    plt.tight_layout()
    fig.savefig(FIG_DIR / "19_confusion_matrix_best_model.png", dpi=110)
    plt.close(fig)

    # ---------------- SAVE BEST MODEL ----------------
    MODELS_DIR.mkdir(exist_ok=True)
    joblib.dump(best_pipe, MODELS_DIR / "best_model.joblib")

    # ---------------- SCORED LEADS + PRIORITY SEGMENTATION ----------------
    X_all = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES].copy()
    all_proba = best_pipe.predict_proba(X_all)[:, 1]
    scored = df.copy()
    scored["subscription_probability"] = all_proba

    # Documented thresholds: tertile-based (data-driven, not arbitrary), computed from actual score distribution
    q_low, q_high = scored["subscription_probability"].quantile([0.66, 0.90])

    def priority(p):
        if p >= q_high:
            return "High"
        elif p >= q_low:
            return "Medium"
        else:
            return "Low"

    scored["lead_priority"] = scored["subscription_probability"].apply(priority)

    PRED_DIR.mkdir(parents=True, exist_ok=True)
    scored_out_cols = ["age", "job", "marital", "education", "contact", "month", "day_of_week",
                        "poutcome", "subscription_probability", "lead_priority", "y"]
    scored[scored_out_cols].to_csv(PRED_DIR / "scored_leads.csv", index=False)

    priority_counts = scored["lead_priority"].value_counts().to_dict()
    priority_actual_rate = scored.groupby("lead_priority")["y_bin"].mean().mul(100).to_dict()

    threshold_doc = {
        "high_threshold_quantile": 0.90,
        "high_threshold_probability": round(float(q_high), 4),
        "medium_threshold_quantile": 0.66,
        "medium_threshold_probability": round(float(q_low), 4),
        "priority_counts": {k: int(v) for k, v in priority_counts.items()},
        "actual_subscription_rate_by_priority_pct": {k: round(v, 2) for k, v in priority_actual_rate.items()},
    }

    # ---------------- SAVE SUMMARY JSON FOR REPORT-WRITING ----------------
    run_summary = {
        "random_state": RANDOM_STATE,
        "train_rows": len(X_train),
        "test_rows": len(X_test),
        "target_rate_train_pct": round(100 * y_train.mean(), 3),
        "target_rate_test_pct": round(100 * y_test.mean(), 3),
        "models_trained": list(models.keys()),
        "best_model": best_model_name,
        "leakage_analysis": leakage_report,
        "lead_priority_thresholds": threshold_doc,
        "xgboost_available": HAS_XGB,
    }
    with open(METRICS_DIR / "run_summary.json", "w") as f:
        json.dump(run_summary, f, indent=2, default=str)

    print("\n=== METRICS TABLE ===")
    print(metrics_df.to_string(index=False))
    print("\n=== LEAKAGE ANALYSIS ===")
    print(json.dumps(leakage_report, indent=2))
    print("\n=== LEAD PRIORITY THRESHOLDS ===")
    print(json.dumps(threshold_doc, indent=2))
    print(f"\nBest model: {best_model_name}")


if __name__ == "__main__":
    main()
