# Data Validation Report

Source file: data/raw/bank-additional-full.csv (preserved as provided)

- MD5 checksum: f6cb2c1256ffe2836b36df321f46e92c
- Rows: 41,188
- Columns: 21
- Target column y present: True
- Target values observed: no, yes
- Target distribution in the raw file: no = 36,548 (88.73%), yes = 4,640 (11.27%)
- Exact duplicate rows: 12
- Missing values (NaN): 0
- Unique job categories: 12
- Duration column present: True

## Columns found
age, job, marital, education, default, housing, loan, contact, month, day_of_week, duration, campaign, pdays, previous, poutcome, emp.var.rate, cons.price.idx, cons.conf.idx, euribor3m, nr.employed, y

## Verdict
PASS — the file structure matches the documented UCI Bank Marketing schema and the validation checks completed successfully.
