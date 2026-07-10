# Feature Engineering Log

- was_contacted_before: 1 if pdays != 999 (i.e., client had a prior contact), else 0
- pdays_capped: pdays value, with the 999 'never contacted' sentinel remapped to -1
- age_group: bucketed age into ['18-25', '26-35', '36-45', '46-55', '56-65', '65+']
- campaign_capped: campaign contact count capped at 10 to reduce outlier influence
- is_high_conversion_month: intentionally not created for production modeling because it used full-dataset target outcomes; original month feature retained
- had_previous_success: 1 if poutcome == 'success'
- economic_stress_index: mean of z-scored [emp_var_rate, cons_price_idx, cons_conf_idx, euribor3m]
- Featured dataset saved to data\processed\bank_marketing_featured.csv — shape (41176, 27)
