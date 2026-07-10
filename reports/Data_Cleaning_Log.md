# Data Cleaning Log

- Rows loaded from raw file: 41,188
- Exact duplicate rows removed: 12, leaving 41,176 rows
- Column names standardized so the raw UCI column names became Python-friendly column names (for example, emp.var.rate -> emp_var_rate)
- Missing values (NaN) after cleaning: 0
- Numeric columns confirmed: age, duration, campaign, pdays, previous, emp_var_rate, cons_price_idx, cons_conf_idx, euribor3m, nr_employed
- The pdays sentinel value 999 was preserved as documented UCI behavior for rows that were never previously contacted; this was not treated as an error
- Cleaned dataset saved to data/processed/bank_marketing_cleaned.csv with shape (41,176, 21)
