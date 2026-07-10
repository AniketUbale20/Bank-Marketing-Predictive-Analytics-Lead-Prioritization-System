# 🏦 Bank Marketing Predictive Analytics & Lead Prioritization System

> An end-to-end Predictive Analytics and Business Intelligence system developed during my **Data Analytics Internship at ReadyNest**, using the official **UCI Bank Marketing Dataset** to predict term-deposit subscription probability, prioritize high-potential leads, prevent target leakage, generate actionable business insights, and present results through an interactive executive dashboard.

---

## 📌 Project Overview

Banks conduct large-scale marketing campaigns to identify customers who may subscribe to term deposits. However, contacting every customer equally can lead to inefficient resource allocation, increased operational costs, repeated outreach, and poor campaign targeting.

This project develops a complete **Predictive Analytics & Lead Prioritization System** that transforms raw bank marketing data into actionable business intelligence.

The complete workflow covers:

**Official UCI Dataset → Data Validation → Data Cleaning → Exploratory Data Analysis → Feature Engineering → Leakage Prevention → Machine Learning → Model Evaluation → Lead Scoring → Business Insights → Interactive BI Dashboard**

The final system helps answer one key business question:

> **Which prospects should be prioritized for outbound marketing campaigns based on their predicted probability of subscribing to a term deposit?**

---

## 🎯 Business Objective

The primary objectives of this project are to:

- Predict term-deposit subscription probability.
- Identify higher-potential prospects before customer outreach.
- Segment prospects into High, Medium, and Low priority groups.
- Improve evidence-based campaign targeting.
- Support efficient allocation of outbound campaign capacity.
- Reduce inefficient and repetitive outreach.
- Generate meaningful customer and campaign insights.
- Compare multiple machine-learning models.
- Prevent target leakage in the production prediction workflow.
- Present analytical results through an interactive Business Intelligence dashboard.

---

## ✨ Key Project Highlights

- ✅ Official UCI Bank Marketing Dataset
- ✅ 41,188 raw records validated
- ✅ 12 duplicate rows identified and removed
- ✅ 41,176 final cleaned records
- ✅ 0 missing values after cleaning
- ✅ 19 EDA visualizations generated
- ✅ 7 engineered features created
- ✅ 3 machine-learning models evaluated
- ✅ Logistic Regression
- ✅ Random Forest
- ✅ XGBoost
- ✅ Random Forest selected as the best overall model
- ✅ 86.39% Accuracy
- ✅ 81.43% ROC-AUC
- ✅ 48.33% PR-AUC
- ✅ Target leakage analysis performed
- ✅ 4,118 High-Priority leads identified
- ✅ Interactive Business Intelligence dashboard
- ✅ CSV-based dashboard data integration
- ✅ Business insights and campaign recommendations
- ✅ Reproducible end-to-end analytics pipeline

---

## 📊 Dataset

This project uses the official **Bank Marketing Dataset** from the **UCI Machine Learning Repository**.

| Attribute | Value |
|---|---|
| Dataset | Bank Marketing |
| Source | UCI Machine Learning Repository |
| DOI | `10.24432/C5K306` |
| Raw Records | 41,188 |
| Raw Columns | 21 |
| Duplicate Rows Detected | 12 |
| Cleaned Records | 41,176 |
| Cleaned Columns | 21 |
| Feature-Engineered Columns | 28 |
| Dashboard Records | 41,176 |
| Dashboard Columns | 23 |
| Missing Values | 0 |
| Target Variable | `y` |
| Target Values | `yes`, `no` |

The final dashboard-ready dataset contains the cleaned customer and campaign attributes along with two important ML-generated fields:

- `subscription_probability`
- `lead_priority`

---

## 🔍 Data Validation

Before performing data cleaning, EDA, or machine learning, the raw dataset was validated against the documented UCI dataset structure.

The validation pipeline checks:

- Raw row count
- Raw column count
- Target-column presence
- Target-value consistency
- Duplicate rows
- Missing values
- Job-category consistency
- Duration-column presence
- Official UCI schema consistency

### Verified Validation Results

| Validation Check | Result |
|---|---|
| Raw Rows | 41,188 ✅ |
| Raw Columns | 21 ✅ |
| Rows Match UCI Documentation | Yes ✅ |
| Columns Match UCI Documentation | Yes ✅ |
| Target Column Present | Yes ✅ |
| Target Values | `no`, `yes` ✅ |
| Target Values Match Documentation | Yes ✅ |
| Target `no` Count | 36,548 |
| Target `yes` Count | 4,640 |
| Historical Subscription Rate | 11.265% |
| Duplicate Rows Detected | 12 |
| NaN Missing Values | 0 |
| Unique Job Categories | 12 |
| Job Categories Match Documentation | Yes ✅ |
| Duration Column Present | Yes ✅ |

This validation stage was important because it ensured that the analysis was performed on the expected official dataset rather than fabricated or structurally incorrect data.

---

## 🧹 Data Cleaning

The data-cleaning pipeline performs the following operations:

- Loads the official raw dataset.
- Removes exact duplicate records.
- Standardizes column names.
- Replaces `.` with `_` in column names.
- Verifies numerical data types.
- Checks for missing values.
- Preserves documented UCI sentinel values.
- Exports the final cleaned dataset.

### Cleaning Results

```text
Rows loaded from raw file: 41,188
Duplicate rows removed: 12
Final cleaned rows: 41,176
Final columns: 21
Missing values: 0
```

### Important Note About `pdays = 999`

The value `999` in the `pdays` column is not treated as a data error.

According to the dataset definition, it represents customers who were **not previously contacted**. Therefore, the value was handled as a documented sentinel value rather than incorrectly removing or imputing it.

---

## 🔬 Exploratory Data Analysis

The project performs comprehensive Exploratory Data Analysis across customer demographics, campaign characteristics, previous campaign outcomes, contact channels, and economic indicators.

The EDA pipeline generates **19 analytical figures**.

### Areas Analyzed

- Target distribution
- Historical subscription rate by job
- Historical subscription rate by month
- Historical subscription rate by contact type
- Historical subscription rate by previous campaign outcome
- Age distribution
- Campaign-contact frequency
- Education-level performance
- Day-of-week analysis
- Economic indicators
- Customer demographic segments
- Historical response patterns

### Selected Historical Observations

| Segment | Historical Observed Subscription Rate |
|---|---:|
| Student | 31.43% |
| Retired | 25.26% |
| Unemployed | 14.20% |
| Admin | 12.97% |
| Management | 11.22% |
| Technician | 10.83% |
| Services | 8.14% |
| Blue-collar | 6.90% |

### Subscription Rate by Contact Type

| Contact Type | Historical Observed Subscription Rate |
|---|---:|
| Cellular | 14.74% |
| Telephone | 5.23% |

### Subscription Rate by Previous Campaign Outcome

| Previous Outcome | Historical Observed Subscription Rate |
|---|---:|
| Success | 65.11% |
| Failure | 14.23% |
| Nonexistent | 8.83% |

### Selected Monthly Historical Rates

| Month | Historical Observed Subscription Rate |
|---|---:|
| March | 50.55% |
| December | 48.90% |
| September | 44.91% |
| October | 43.93% |
| April | 20.49% |

> **Important:** These values represent historical observed associations within the dataset. They do not prove causation and should not be interpreted as guaranteed future conversion rates.

---

## ⚙️ Feature Engineering

The feature-engineering pipeline creates additional analytical and predictive variables to improve data representation and support modeling.

### Engineered Features

| Feature | Description |
|---|---|
| `was_contacted_before` | 1 if the customer had previous contact, otherwise 0 |
| `pdays_capped` | Maps the `999` never-contacted sentinel to `-1` |
| `age_group` | Groups customer age into meaningful ranges |
| `campaign_capped` | Caps campaign contact count at 10 to reduce outlier influence |
| `is_high_conversion_month` | Identifies historically higher-subscription months |
| `had_previous_success` | Indicates previous campaign success |
| `economic_stress_index` | Composite indicator derived from standardized economic variables |

### Age Groups

The following age segments were created:

- 18–25
- 26–35
- 36–45
- 46–55
- 56–65
- 65+

### Final Feature-Engineered Dataset

```text
41,176 rows × 28 columns
```

---

## ⚠️ Target Leakage Prevention

One of the most important methodological decisions in this project was excluding the `duration` feature from the production pre-call prediction model.

### Why Was `duration` Excluded?

The `duration` variable represents the duration of the marketing call.

However, call duration is only known **after the call has occurred or completed**.

The business objective is to predict which prospects should be prioritized **before making the call**. Therefore, using `duration` would provide information unavailable at prediction time and introduce **target leakage**.

### Leakage Analysis Results

| Model Configuration | ROC-AUC | F1 Score |
|---|---:|---:|
| Diagnostic Benchmark With `duration` | 94.02% | 60.14% |
| Production Model Without `duration` | 81.43% | 51.20% |

The higher diagnostic score demonstrates why leakage prevention is critical.

The production model intentionally excludes `duration` to ensure that predictions are based only on information available before customer outreach.

> **Production principle:** A realistic model with lower evaluation metrics is more valuable than an artificially inflated model that uses information unavailable at prediction time.

---

## 🤖 Machine Learning Models

Three machine-learning models were trained and evaluated:

1. Logistic Regression
2. Random Forest
3. XGBoost

The models were evaluated using multiple classification metrics because the target distribution is imbalanced.

### Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC

---

## 📈 Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| **Random Forest** | **86.39%** | **42.95%** | 63.36% | **51.20%** | **81.43%** | **48.33%** |
| XGBoost | 84.86% | 39.33% | 63.36% | 48.53% | 80.17% | 46.70% |
| Logistic Regression | 83.12% | 36.12% | **64.76%** | 46.37% | 80.07% | 44.60% |

---

## 🏆 Best Model: Random Forest

Random Forest was selected as the best overall production model.

It achieved:

| Metric | Score |
|---|---:|
| Accuracy | 86.39% |
| Precision | 42.95% |
| Recall | 63.36% |
| F1 Score | 51.20% |
| ROC-AUC | 81.43% |
| PR-AUC | 48.33% |

Random Forest provided the strongest overall balance across:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC

Although Logistic Regression achieved slightly higher recall, Random Forest delivered better overall classification performance and was therefore selected as the best model for lead scoring.

---

## 🎯 Lead Prioritization System

The selected Random Forest model generates a predicted subscription probability for each prospect.

The scored prospects are segmented into three priority groups:

- 🔥 High Priority
- ⚡ Medium Priority
- 📘 Low Priority

### Lead Priority Results

| Priority | Lead Count | Share of Dataset | Historical Observed Subscription Rate |
|---|---:|---:|---:|
| 🔥 High | 4,118 | 10.00% | 62.51% |
| ⚡ Medium | 9,882 | 24.00% | 14.28% |
| 📘 Low | 27,176 | 66.00% | 2.41% |

### Priority Thresholds

```text
High Priority:
Probability ≥ 0.7235

Medium Priority:
Probability ≥ 0.3518 and < 0.7235

Low Priority:
Probability < 0.3518
```

The thresholds were derived from the actual predicted probability distribution:

- High threshold: 90th percentile
- Medium threshold: 66th percentile

> Historical observed subscription rates within priority groups are retrospective analytical results. They do not guarantee future customer behavior.

---

## 💡 Key Business Insights

The analysis generated several evidence-based observations.

### 1. High-Priority Leads Show Stronger Historical Response

The High-Priority segment contains **4,118 leads** and shows a historical observed subscription rate of **62.51%**, compared with:

- Medium Priority: 14.28%
- Low Priority: 2.41%

This supports using the High-Priority segment as the first group for limited outbound campaign capacity.

### 2. Previous Campaign Success Is a Strong Signal

Customers with a previous campaign outcome of `success` showed a historical observed subscription rate of approximately **65.11%**.

This indicates that previous campaign outcomes can provide useful predictive information.

### 3. Cellular Contact Historically Outperformed Telephone Contact

Historical subscription rates were:

- Cellular: 14.74%
- Telephone: 5.23%

This is an observed historical association and does not by itself prove that changing the contact channel will cause higher conversion.

### 4. Certain Occupational Groups Showed Higher Historical Rates

Students and retired customers showed stronger historical observed subscription rates than several other occupational groups.

### 5. Campaign Contact Frequency Should Be Monitored

Repeated outreach does not automatically imply stronger customer response. Campaign teams should monitor contact frequency to reduce inefficient or excessive outreach.

### 6. Prioritization Can Support Campaign Capacity Allocation

Instead of treating all prospects equally, predicted probabilities can help rank prospects and support more efficient campaign planning.

---

## 📊 Interactive Business Intelligence Dashboard

The project includes an interactive web-based Business Intelligence dashboard designed to present customer intelligence, model performance, lead prioritization, data credibility, and business insights.

### Dashboard Features

- Premium executive-grade dark UI
- Multi-page navigation
- Dynamic KPI cards
- Interactive charts
- CSV-based data integration
- Customer and campaign filters
- Model performance comparison
- Lead-priority analysis
- Searchable lead-scoring table
- Data credibility section
- Methodology workflow
- Target leakage explanation
- Responsive layout

---

## 🖥️ Dashboard Pages

### 1️⃣ Executive Overview

The Executive Overview provides a concise summary of the complete project.

Includes:

- Total records
- Actual subscribers
- Historical subscription rate
- Best model
- ROC-AUC
- PR-AUC
- High-priority leads
- Historical target distribution
- Lead-priority distribution
- Model comparison
- Historical observed subscription rate by priority
- Executive insights

---

### 2️⃣ Customer & Campaign Intelligence

Provides deeper analysis of customer segments and marketing campaign behavior.

Includes:

- Subscription rate by job
- Subscription rate by month
- Subscription rate by contact type
- Subscription rate by previous campaign outcome
- Age distribution
- Campaign contacts vs subscription
- Education-level analysis
- Day-of-week analysis

Interactive filters may include:

- Job
- Marital status
- Education
- Contact type
- Month
- Day of week
- Previous campaign outcome
- Lead priority

---

### 3️⃣ Model Performance & Predictive Intelligence

Provides transparent evaluation of the machine-learning models.

Includes:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC
- Logistic Regression comparison
- Random Forest comparison
- XGBoost comparison
- Confusion matrix
- Feature importance
- Predicted probability distribution
- Probability bands
- Leakage-prevention explanation

---

### 4️⃣ Lead Prioritization & Business Actions

Focuses on transforming ML predictions into actionable campaign segments.

Includes:

- High-priority leads
- Medium-priority leads
- Low-priority leads
- Priority distribution
- Average predicted probability by priority
- Historical observed subscription rate by priority
- Priority comparison
- Lead-scoring table
- Business recommendations

---

### 5️⃣ Data Credibility & Methodology

Provides evidence that the project uses a traceable and reproducible analytics workflow.

Includes:

- Verified official UCI dataset
- Dataset source
- DOI
- Raw row verification
- Raw column verification
- Duplicate detection
- Missing-value validation
- Target verification
- Schema validation
- Complete methodology workflow
- Target leakage explanation
- Project limitations

---

## 📤 Dashboard Data Package

The dashboard uses a dedicated data package containing:

```text
bank_marketing_dashboard.csv
model_comparison.csv
confusion_matrix.csv
feature_importance.csv
```

### Main Dashboard Dataset

```text
Rows: 41,176
Columns: 23
Missing Values: 0
```

The dashboard-ready dataset includes:

```text
age
job
marital
education
default
housing
loan
contact
month
day_of_week
duration
campaign
pdays
previous
poutcome
emp_var_rate
cons_price_idx
cons_conf_idx
euribor3m
nr_employed
y
subscription_probability
lead_priority
```

---

## 🛠️ Tech Stack

### Data Analytics

- Python
- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn
- Chart.js

### Machine Learning

- Scikit-learn
- XGBoost

### Business Intelligence & Dashboard

- HTML5
- CSS3
- JavaScript
- Chart.js
- Papa Parse

### Development & Version Control

- Visual Studio Code
- Git
- GitHub

---

## 📁 Project Structure

```text
Bank-Marketing-Predictive-Analytics/
│
├── data/
│   ├── raw/
│   │   └── bank-additional-full.csv
│   │
│   ├── processed/
│   │   ├── bank_marketing_cleaned.csv
│   │   └── bank_marketing_featured.csv
│   │
│   └── predictions/
│       └── scored_leads.csv
│
├── src/
│   ├── data_validation.py
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   ├── export_dashboard_data.py
│   ├── export_dashboard_csv.py
│   └── export_complete_dashboard_package.py
│
├── dashboard/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   ├── app.js
│   │   ├── charts.js
│   │   ├── filters.js
│   │   └── table.js
│   └── data/
│       ├── bank_marketing_dashboard.csv
│       ├── model_comparison.csv
│       ├── confusion_matrix.csv
│       └── feature_importance.csv
│
├── outputs/
│   ├── figures/
│   └── metrics/
│
├── models/
│
├── reports/
│   ├── Final_Project_Report.md
│   ├── Business_Insights_Report.md
│   ├── Model_Evaluation_Report.md
│   └── PROJECT_AUDIT.md
│
├── run_pipeline.py
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Bank-Marketing-Predictive-Analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### macOS / Linux

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Complete Analytics Pipeline

```bash
python run_pipeline.py
```

The pipeline executes:

1. Data Validation
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Machine Learning & Evaluation

### 6. Export Dashboard-Ready CSV

```bash
python src/export_dashboard_csv.py
```

### 7. Export Complete Dashboard Data Package

```bash
python src/export_complete_dashboard_package.py
```

### 8. Run the Interactive Dashboard

From the project root:

```bash
python -m http.server 8000
```

Then open the dashboard in your browser:

```text
http://127.0.0.1:8000/dashboard/
```

---

## 🔄 Complete Project Workflow

```text
Official UCI Bank Marketing Dataset
                ↓
        Data Validation
                ↓
       Duplicate Detection
                ↓
          Data Cleaning
                ↓
   Exploratory Data Analysis
                ↓
       Feature Engineering
                ↓
     Target Leakage Prevention
                ↓
       Machine Learning Models
        ↙        ↓        ↘
 Logistic    Random      XGBoost
Regression   Forest
        ↘        ↓        ↙
         Model Evaluation
                ↓
      Best Model Selection
         Random Forest
                ↓
 Subscription Probability Scoring
                ↓
        Lead Prioritization
                ↓
    High / Medium / Low Leads
                ↓
       Business Insights
                ↓
 Interactive BI Dashboard
```

---

## 📋 Reproducibility

The complete project can be reproduced through:

```bash
python run_pipeline.py
```

The pipeline validates, cleans, analyzes, engineers features, trains models, evaluates performance, and generates project artifacts.

The dashboard data package can then be generated through:

```bash
python src/export_complete_dashboard_package.py
```

This ensures that the dashboard is based on exported analytical outputs rather than manually entered or fabricated values.

---

## 🔐 Data Integrity Principles

This project follows several important analytical integrity principles:

- No fake customer records are introduced.
- No random analytical values are used in final results.
- Model metrics come from actual evaluation outputs.
- Dashboard KPIs are based on project-generated data.
- Historical observed rates are clearly distinguished from predicted probabilities.
- Target leakage is explicitly analyzed and prevented.
- Dataset validation is performed before modeling.
- Duplicate records are removed transparently.
- Project limitations are documented.

---

## ⚠️ Project Limitations

This project has several important limitations:

- Historical observational data does not prove causation.
- Historical subscription rates do not guarantee future customer behavior.
- Predicted probabilities are model estimates, not guaranteed outcomes.
- Model performance may change on future campaign data.
- The project uses historical bank marketing data and may not fully represent current market behavior.
- Lead-priority thresholds may require recalibration as new data becomes available.
- Prospective validation is recommended before real-world deployment.
- Real production deployment would require monitoring for model drift, data drift, calibration, fairness, and changing campaign conditions.

---

## 🔮 Future Improvements

Potential future enhancements include:

- Real-time prediction API using FastAPI.
- Model monitoring dashboard.
- Data-drift detection.
- Model-drift monitoring.
- SHAP-based model explainability.
- Probability calibration analysis.
- Automated model retraining.
- Cloud deployment.
- Authentication and user roles.
- Database integration.
- Campaign cost-benefit analysis.
- Expected-value-based lead prioritization.
- A/B testing framework for campaign strategies.
- Automated PDF business reports.

---

## 🎓 Internship Context

This project was developed during my **Data Analytics Internship at ReadyNest** as part of a Predictive Analytics task.

The project provided practical experience across the complete analytics lifecycle:

- Data collection
- Data validation
- Data preprocessing
- Exploratory data analysis
- Feature engineering
- Machine learning
- Classification modeling
- Model evaluation
- Target leakage prevention
- Predictive lead scoring
- Business intelligence
- Data visualization
- Business recommendations
- Interactive dashboard development
- Technical documentation
- Git and GitHub

---

## 👨‍💻 Author

**Aniket Ubale**

Final-Year Computer Engineering Student  
AI/ML Enthusiast | Data Analytics

GitHub: **AniketUbale20**

---

## 🙏 Acknowledgements

Special thanks to:

- **ReadyNest** — for providing the internship opportunity and practical Predictive Analytics project task.
- **UCI Machine Learning Repository** — for providing the official Bank Marketing dataset.
- The open-source Python, machine-learning, and data-visualization communities.

---

## 📜 Usage

This project is intended for:

- Educational purposes
- Internship evaluation
- Portfolio demonstration
- Data analytics learning
- Machine-learning experimentation
- Business intelligence demonstration

For real-world banking deployment, additional validation, governance, security, compliance, monitoring, fairness analysis, and prospective testing would be required.

---

## ⭐ Support

If you found this project useful or interesting, consider giving the repository a **⭐ star**.

Feedback and suggestions are always welcome.

---

<p align="center">
  <strong>Built with Python, Machine Learning, Business Intelligence, and Data-Driven Decision Making.</strong>
</p>

<p align="center">
  Developed during the Data Analytics Internship at <strong>ReadyNest</strong>.
</p>
