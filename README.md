# Bank Marketing Intelligence & Term Deposit Subscription Prediction System

This project predicts whether a client is likely to subscribe to a bank term deposit using only information that would be available before a call is made, and it turns those predictions into a lead-priority segmentation for a telemarketing workflow.

## Data
- Source: UCI Machine Learning Repository, Bank Marketing dataset, DOI [10.24432/C5K306](https://doi.org/10.24432/C5K306).
- The current project copy is a local file that was manually downloaded from the official UCI source and validated against the documented UCI schema.
- Raw dataset dimensions: 41,188 rows × 21 columns.
- Cleaned dataset dimensions after duplicate removal: 41,176 rows × 21 columns.
- Overall positive target rate in the cleaned data: 11.27%.

## Key result
A Random Forest model trained on pre-call features only (with duration excluded) achieved an ROC-AUC of 0.8155 and an F1 score of 0.5117 on the held-out test set. In the historical data, the High-priority segment had an observed subscription rate of 62.77%, compared with 2.37% for the Low-priority segment. Full details are in [reports/Model_Evaluation_Report.md](reports/Model_Evaluation_Report.md).

## Leakage note
Call duration is only known after a call finishes. Because the business objective is to prioritize leads before the call, duration was excluded from the production model to avoid target leakage and to keep the scoring setup realistic. The model comparison includes a diagnostic benchmark with duration only for documentation purposes.

## Project structure
```text
Bank-Marketing-Predictive-Analytics/
├── dashboard/                        # interactive web dashboard
├── data/
│   ├── raw/                          # official UCI source copy, never modified
│   ├── processed/                    # cleaned + feature-engineered data
│   └── predictions/                  # scored_leads.csv
├── src/                              # pipeline scripts and dashboard export
│   ├── data_validation.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   └── export_dashboard_data.py
├── outputs/
│   ├── figures/                      # 19 generated charts
│   ├── metrics/                      # model comparison, confusion matrix, feature importance, run_summary.json
│   └── tables/                       # validation_summary.csv
├── models/
│   └── best_model.joblib             # fitted sklearn pipeline for production scoring
├── reports/                          # human-readable reports
├── run_pipeline.py                   # full reproducible pipeline
├── requirements.txt
└── PROJECT_AUDIT.md
```

## How to reproduce
```bash
pip install -r requirements.txt
python run_pipeline.py
```
This runs validation → cleaning → EDA → feature engineering → modeling → dashboard-data export, regenerating the artifacts under data/processed/, data/predictions/, outputs/, models/, and dashboard/data/.

## Dashboard
A premium, responsive website dashboard is available in [dashboard/index.html](dashboard/index.html). To view it locally:

```bash
python -m http.server 8000
```
Then open http://localhost:8000/dashboard/.

## Reports
| Report | Contents |
|---|---|
| [reports/DATA_SOURCE.md](reports/DATA_SOURCE.md) | Dataset provenance and verification against UCI documentation |
| [reports/Data_Validation_Report.md](reports/Data_Validation_Report.md) | Automated schema and structure validation results |
| [reports/Data_Cleaning_Log.md](reports/Data_Cleaning_Log.md) | Cleaning transformations and row-count changes |
| [reports/EDA_Report.md](reports/EDA_Report.md) | EDA summary supporting the generated figures |
| [reports/Feature_Engineering_Log.md](reports/Feature_Engineering_Log.md) | Engineered features and leakage-safe handling |
| [reports/Model_Evaluation_Report.md](reports/Model_Evaluation_Report.md) | Leakage analysis, model comparison, confusion matrix, feature importance, and lead segmentation |
| [reports/Business_Insights_Report.md](reports/Business_Insights_Report.md) | Evidence-based business insights with caution statements |
| [reports/Final_Project_Report.md](reports/Final_Project_Report.md) | Consolidated end-to-end summary |

## Modeling approach
- Models: Logistic Regression, Random Forest, and XGBoost were trained on the same stratified 80/20 split with random_state 42 and evaluated on the same held-out test set.
- Preprocessing used an sklearn Pipeline and ColumnTransformer so preprocessing statistics were fit only on the training data.
- Class imbalance was handled with class-weighting rather than by discarding data.
- Model selection emphasized ROC-AUC, PR-AUC, and F1 rather than accuracy alone.

## Known limitations
See [reports/Final_Project_Report.md](reports/Final_Project_Report.md) for the full list. The main caveat is that the dataset is observational and does not contain an explicit timestamp column, so the split is stratified random rather than strictly chronological. The project therefore presents historical associations and predictive performance rather than a guarantee of future conversion.
