# Final Project Report
## Bank Marketing Intelligence & Term Deposit Subscription Prediction System

### 1. Problem statement
A bank runs outbound telemarketing campaigns to sell term deposits. Calling every client is expensive and inefficient, so the project focuses on prioritizing leads before the call using information that is available at that point in time.

### 2. Data source
The project uses the official UCI Machine Learning Repository Bank Marketing dataset, DOI 10.24432/C5K306. The local copy in the repository was manually downloaded from the official UCI source and validated against the documented schema. Full provenance is in [reports/DATA_SOURCE.md](DATA_SOURCE.md), and validation results are in [reports/Data_Validation_Report.md](Data_Validation_Report.md).

### 3. Data overview
- Raw file: 41,188 rows × 21 columns
- After duplicate removal: 41,176 rows × 21 columns
- Target distribution in the cleaned data: 36,537 no (88.73%) and 4,639 yes (11.27%)
- Missing values: 0

### 4. Methodology summary
1. Validation — confirmed the raw file structure against the official UCI schema.
2. Cleaning — removed 12 exact duplicate rows and standardized column names.
3. EDA — generated 19 figures covering target distribution, demographics, contact/channel patterns, campaign intensity, previous outcomes, and macroeconomic indicators.
4. Feature engineering — created leakage-safe engineered features including was_contacted_before, pdays_capped, age_group, campaign_capped, had_previous_success, and economic_stress_index. The month-based is_high_conversion_month flag was intentionally not used in production modeling because it depended on full-dataset target outcomes.
5. Leakage analysis — quantified the effect of duration and excluded it from the production model because it is only known after the call completes.
6. Modeling — trained Logistic Regression, Random Forest, and XGBoost in sklearn Pipelines with preprocessing fit only on the training fold.
7. Evaluation — reported accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix, and feature importances.
8. Lead scoring — generated probability scores and segmented leads into High, Medium, and Low priority based on the observed score distribution.

### 5. Results
Best model: Random Forest (production feature set, duration excluded)

| Metric | Value |
|---|---:|
| Accuracy | 86.38% |
| Precision | 42.92% |
| Recall | 63.36% |
| F1 | 51.17% |
| ROC-AUC | 81.55% |
| PR-AUC | 48.34% |

The full comparison is in [outputs/metrics/model_comparison.csv](../outputs/metrics/model_comparison.csv), the confusion matrix is in [outputs/metrics/confusion_matrix.csv](../outputs/metrics/confusion_matrix.csv), and the feature importances are in [outputs/metrics/feature_importance.csv](../outputs/metrics/feature_importance.csv).

### 6. Lead priority segmentation

| Priority | Leads | Historical observed subscription rate |
|---|---:|---:|
| High | 4,118 | 62.77% |
| Medium | 9,882 | 14.28% |
| Low | 27,176 | 2.37% |

These are historical observations from the dataset and should be interpreted cautiously as evidence for prioritization, not guarantees of future conversion.

### 7. Business insights
See [reports/Business_Insights_Report.md](Business_Insights_Report.md) for evidence-backed findings with explicit caution around causal interpretation.

### 8. Known limitations
- The dataset is observational and does not contain a timestamp column, so the split is stratified random rather than strictly chronological.
- The project reports historical associations and predictive performance rather than guaranteed future conversion outcomes.
- Precision on the positive class is moderate, so not every flagged lead will convert.
- The `illiterate` education category has very small support in this dataset, so any insight from it should be treated cautiously.

### 9. Suggested next steps
- Validate the prioritization logic on a future campaign dataset.
- Add transparent local explainability for individual predictions.
- Re-run the workflow with a genuine temporal split if a timestamp field becomes available.
