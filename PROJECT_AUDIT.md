# Project Audit

## PASS
- The latest pipeline run completed successfully.
- The raw dataset was validated against the official UCI Bank Marketing schema.
- The production modeling workflow excludes duration to avoid leakage.
- The production feature set no longer uses the target-derived month flag.
- The dashboard data is generated from the latest project artifacts.

## FIXED
- Updated the documentation to match the latest verified metrics and thresholds.
- Replaced outdated model performance values with the latest run outputs.
- Replaced outdated lead-priority rates with the latest segmentation results.
- Corrected the data source description to reflect official UCI provenance.
- Reframed the business insights as historical associations with appropriate caution.

## WARNINGS
- The dataset is observational and lacks a timestamp column, so the split is stratified random rather than strictly chronological.
- The reported lead-priority rates are historical observations and should be validated on unseen future campaign data before operational deployment.

## KNOWN LIMITATIONS
- The project uses historical data only and should not be interpreted as a guarantee of future conversion.
- Precision is moderate, so some flagged leads will not subscribe.

## OPTIONAL FUTURE IMPROVEMENTS
- Add local explainability for individual predictions.
- Re-run with a true temporal split if a timestamp field becomes available.
- Add richer export and filtering for the dashboard.
