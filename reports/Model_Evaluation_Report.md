# Model Evaluation Report

## Setup
- Target: y (term deposit subscription), binarized as y_bin (1 = yes, 0 = no).
- Production feature set: all pre-call features. Duration is explicitly excluded from production modeling because it is only known after the call is completed.
- Split: stratified train/test, 80/20, random_state=42.
  - Train rows: 32,940 (target rate 11.266%)
  - Test rows: 8,236 (target rate 11.268%)
  - The split is stratified because no explicit chronological timestamp is available in the distributed dataset, so a random stratified split is the most defensible standard choice disclosed in the project documentation.
- Preprocessing: ColumnTransformer with StandardScaler for numeric features and OneHotEncoder for categorical features, wrapped in an sklearn Pipeline for each model. Preprocessing was fit only on the training fold.
- Class imbalance handling: class_weight="balanced" for Logistic Regression and Random Forest; scale_pos_weight was computed from the training-set class ratio for XGBoost.

## Leakage Analysis — duration

| Item | Value |
|---|---:|
| Correlation of duration with target | 0.4053 |
| Benchmark Logistic Regression with duration — ROC-AUC | 0.9402 |
| Benchmark Logistic Regression with duration — F1 | 0.6009 |
| Production Logistic Regression without duration — ROC-AUC | 0.8007 |
| Production Logistic Regression without duration — F1 | 0.4636 |

Finding: including duration greatly inflates the benchmark model's performance on the same test split. This is a measurable leakage effect rather than a theoretical concern. The business objective is to prioritize leads before a call, so duration is not used in production predictions.

## Model comparison (production feature set, duration excluded)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Random Forest | 86.38% | 42.92% | 63.36% | 51.17% | 81.55% | 48.34% |
| XGBoost | 84.85% | 39.33% | 63.58% | 48.60% | 80.10% | 46.75% |
| Logistic Regression | 83.11% | 36.10% | 64.76% | 46.36% | 80.07% | 44.59% |

All three models were trained and evaluated on the same held-out test set, so the comparison is fair. Random Forest was selected as the production model because it achieved the highest ROC-AUC, F1, and PR-AUC among the candidates.

## Confusion matrix — Random Forest (test set, n=8,236)

| | Predicted No | Predicted Yes |
|---|---:|---:|
| Actual No | 6,526 | 782 |
| Actual Yes | 340 | 588 |

- True negatives: 6,526
- False positives: 782
- False negatives: 340
- True positives: 588

## Top feature importances (Random Forest)

| Rank | Feature | Importance |
|---|---|---:|
| 1 | euribor3m | 0.1273 |
| 2 | nr_employed | 0.1258 |
| 3 | economic_stress_index | 0.1168 |
| 4 | emp_var_rate | 0.0841 |
| 5 | cons_conf_idx | 0.0498 |
| 6 | age | 0.0378 |
| 7 | cons_price_idx | 0.0358 |
| 8 | pdays_capped | 0.0319 |
| 9 | had_previous_success | 0.0282 |
| 10 | was_contacted_before | 0.0263 |

This pattern is consistent with the EDA findings: macroeconomic and campaign-history variables carry substantial predictive signal.

## Lead priority segmentation

Thresholds were derived from the actual score distribution rather than arbitrary round numbers.

| Priority | Threshold (probability) | Leads | Historical observed subscription rate |
|---|---|---:|---:|
| High | >= 0.7241 | 4,118 | 62.77% |
| Medium | 0.3522 to below 0.7241 | 9,882 | 14.28% |
| Low | below 0.3522 | 27,176 | 2.37% |

These observed rates are historical associations from the dataset and should be viewed as evidence for prioritization experiments rather than guaranteed future conversion performance.
