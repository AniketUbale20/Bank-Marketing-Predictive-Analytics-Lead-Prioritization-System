# Data Source Documentation

## Dataset
Bank Marketing, stored locally as data/raw/bank-additional-full.csv.

## Official source
- UCI Machine Learning Repository
- Dataset: Bank Marketing
- DOI: https://doi.org/10.24432/C5K306
- Academic citation: S. Moro, P. Cortez, and P. Rita. "A Data-Driven Approach to Predict the Success of Bank Telemarketing." Decision Support Systems, 62:22-31, 2014.

## Provenance note
The current project copy was manually downloaded from the official UCI source and stored locally in the project repository. The dataset is therefore treated as an official UCI-origin dataset rather than a GitHub mirror copy.

## Privacy and credibility note
The UCI Bank Marketing dataset contains anonymized banking campaign records. Individual customer identities are not publicly disclosed in the dataset. Its credibility comes from official UCI provenance, a documented schema, a DOI, an academic paper, and reproducible validation checks performed in this project.

## Verification against official UCI documentation
| Documented property | Verified in this project | Result |
|---|---|---|
| 41,188 rows | 41,188 rows | Pass |
| 21 columns | 21 columns | Pass |
| Target variable y with yes/no values | Present and validated | Pass |
| 12 job categories | 12 categories found | Pass |
| Documented `pdays` sentinel value 999 | Confirmed | Pass |
| `duration` documented as leakage-only | Present, excluded from production model | Pass |

Raw file MD5 checksum: f6cb2c1256ffe2836b36df321f46e92c

## Data integrity guarantee
The raw file in data/raw/ is not modified by the pipeline. Cleaning, EDA, feature engineering, modeling, and scoring all write to data/processed/, data/predictions/, outputs/, models/, and dashboard/data/.
