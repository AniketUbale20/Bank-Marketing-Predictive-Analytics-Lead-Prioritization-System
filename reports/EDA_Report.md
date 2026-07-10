# EDA Report

Dataset: `data/processed/bank_marketing_cleaned.csv`, shape (41176, 22)


## Target distribution
{'no': 36537, 'yes': 4639}


## Age
Mean: 40.02, Median: 38.0


## Subscription rate by job (%)
{'student': 31.428571428571427, 'retired': 25.261932479627475, 'unemployed': 14.201183431952662, 'admin.': 12.966695460216911, 'management': 11.21751025991792, 'unknown': 11.212121212121213, 'technician': 10.832467725181779, 'self-employed': 10.48557353976073, 'housemaid': 10.0, 'entrepreneur': 8.516483516483516, 'services': 8.14217292664482, 'blue-collar': 6.895061061277423}


## Subscription rate by education (%)
{'illiterate': 22.22222222222222, 'unknown': 14.508670520231215, 'university.degree': 13.720815521210127, 'professional.course': 11.354961832061068, 'high.school': 10.838940285954584, 'basic.4y': 10.24904214559387, 'basic.6y': 8.206023570493235, 'basic.9y': 7.82464846980976}


## Subscription rate by marital status (%)
{'unknown': 15.0, 'single': 14.008993427879627, 'divorced': 10.323140316634136, 'married': 10.156093254684805}


## Subscription rate by housing loan (%)
{'yes': 11.622085206990867, 'no': 10.878323932312652, 'unknown': 10.808080808080808}


## Subscription rate by personal loan (%)
{'no': 11.341269373563557, 'yes': 10.931498079385403, 'unknown': 10.808080808080808}


## Subscription rate by contact type (%)
{'cellular': 14.738855940309929, 'telephone': 5.232364869357091}


## Subscription rate by month (%)
{'mar': 50.54945054945055, 'apr': 20.486507031546942, 'may': 6.435679523498221, 'jun': 10.511470477623167, 'jul': 9.038917561724089, 'aug': 10.60556994818653, 'sep': 44.91228070175438, 'oct': 43.93305439330544, 'nov': 10.146341463414634, 'dec': 48.9010989010989}


## Subscription rate by day of week (%)
{'mon': 9.950657894736842, 'tue': 11.785802621815483, 'wed': 11.667076469141874, 'thu': 12.1141796240427, 'fri': 10.810120112445693}


## Subscription rate by campaign contact count (%)
{1: 13.0373142792333, 2: 11.459121877365632, 3: 10.749063670411985, 4: 9.39622641509434, 5: 7.5046904315197, 6: 7.6608784473953015, 7: 6.041335453100159, 8: 4.25, 9: 6.007067137809187, 10: 3.5648994515539303}


## Subscription rate by previous campaign outcome (%)
{'success': 65.1128914785142, 'failure': 14.22859830667921, 'nonexistent': 8.832381648898766}


## Macro indicator means by outcome
{'emp_var_rate': {'no': 0.2488846922297944, 'yes': -1.2330890278077171}, 'cons_price_idx': {'no': 93.60379779401703, 'yes': 93.35457684845872}, 'cons_conf_idx': {'no': -40.593231518734434, 'yes': -39.79111877559819}, 'euribor3m': {'no': 3.8114816213701177, 'yes': 2.1233617158870444}}


## Figures generated (outputs/figures/)

- 01_target_distribution.png
- 02_subscription_rate_pie.png
- 03_age_distribution.png
- 04_subscription_by_job.png
- 05_subscription_by_education.png
- 06_subscription_by_marital.png
- 07_subscription_by_housing_loan.png
- 08_subscription_by_personal_loan.png
- 09_subscription_by_contact_type.png
- 10_subscription_by_month.png
- 11_subscription_by_day_of_week.png
- 12_campaign_contacts_vs_subscription.png
- 13_previous_outcome_vs_subscription.png
- 14_macro_indicators_vs_subscription.png
- 15_correlation_heatmap.png
- 16_feature_importance.png
- 17_roc_curves_comparison.png
- 18_pr_curves_comparison.png
- 19_confusion_matrix_best_model.png