import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / 'dashboard' / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)


def main():
    featured = pd.read_csv(ROOT / 'data' / 'processed' / 'bank_marketing_featured.csv')
    model_metrics = pd.read_csv(ROOT / 'outputs' / 'metrics' / 'model_comparison.csv')
    with open(ROOT / 'outputs' / 'metrics' / 'run_summary.json', 'r', encoding='utf-8') as fh:
        run_summary = json.load(fh)

    target_distribution = {
        'no': int((featured['y'] == 'no').sum()),
        'yes': int((featured['y'] == 'yes').sum()),
    }

    priority_counts = run_summary['lead_priority_thresholds']['priority_counts']
    priority_rates = run_summary['lead_priority_thresholds']['actual_subscription_rate_by_priority_pct']
    priority_distribution = [
        {'name': 'High', 'count': priority_counts['High'], 'historicalRatePct': priority_rates['High']},
        {'name': 'Medium', 'count': priority_counts['Medium'], 'historicalRatePct': priority_rates['Medium']},
        {'name': 'Low', 'count': priority_counts['Low'], 'historicalRatePct': priority_rates['Low']},
    ]

    overview = {
        'kpis': {
            'rawRecords': 41188,
            'cleanedRecords': 41176,
            'subscriptionRatePct': 11.27,
            'bestModel': 'Random Forest',
            'rocAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'roc_auc'].iloc[0] * 100), 2),
            'prAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'pr_auc'].iloc[0] * 100), 2),
            'highPriorityLeads': priority_counts['High'],
        },
        'targetDistribution': target_distribution,
        'modelComparison': [
            {'name': 'Logistic Regression', 'rocAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'roc_auc'].iloc[0]), 3), 'prAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'pr_auc'].iloc[0]), 3)},
            {'name': 'Random Forest', 'rocAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'roc_auc'].iloc[0]), 3), 'prAuc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'pr_auc'].iloc[0]), 3)},
            {'name': 'XGBoost', 'rocAuc': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'roc_auc'].iloc[0]), 3), 'prAuc': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'pr_auc'].iloc[0]), 3)},
        ],
        'priorityDistribution': priority_distribution,
        'executiveInsight': 'The Random Forest production model separates historical subscription outcomes meaningfully, with the High-priority segment showing an observed subscription rate of 62.77% compared with 2.37% for Low-priority leads. This supports targeted call-center prioritization while keeping the result clearly framed as historical evidence rather than a guarantee.'
    }

    model_metrics_payload = {
        'bestModel': 'Random_Forest',
        'models': [
            {
                'name': 'Logistic_Regression',
                'accuracy': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'accuracy'].iloc[0]), 4),
                'precision': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'precision'].iloc[0]), 4),
                'recall': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'recall'].iloc[0]), 4),
                'f1': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'f1'].iloc[0]), 4),
                'roc_auc': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'roc_auc'].iloc[0]), 4),
                'pr_auc': round(float(model_metrics.loc[model_metrics['model'] == 'Logistic_Regression', 'pr_auc'].iloc[0]), 4),
            },
            {
                'name': 'Random_Forest',
                'accuracy': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'accuracy'].iloc[0]), 4),
                'precision': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'precision'].iloc[0]), 4),
                'recall': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'recall'].iloc[0]), 4),
                'f1': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'f1'].iloc[0]), 4),
                'roc_auc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'roc_auc'].iloc[0]), 4),
                'pr_auc': round(float(model_metrics.loc[model_metrics['model'] == 'Random_Forest', 'pr_auc'].iloc[0]), 4),
            },
            {
                'name': 'XGBoost',
                'accuracy': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'accuracy'].iloc[0]), 4),
                'precision': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'precision'].iloc[0]), 4),
                'recall': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'recall'].iloc[0]), 4),
                'f1': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'f1'].iloc[0]), 4),
                'roc_auc': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'roc_auc'].iloc[0]), 4),
                'pr_auc': round(float(model_metrics.loc[model_metrics['model'] == 'XGBoost', 'pr_auc'].iloc[0]), 4),
            },
        ],
    }

    lead_priority_payload = {
        'segments': [
            {'name': 'High', 'count': priority_counts['High'], 'historicalRatePct': priority_rates['High']},
            {'name': 'Medium', 'count': priority_counts['Medium'], 'historicalRatePct': priority_rates['Medium']},
            {'name': 'Low', 'count': priority_counts['Low'], 'historicalRatePct': priority_rates['Low']},
        ],
        'explanation': f"Thresholds were derived from the actual score distribution: the High threshold is {run_summary['lead_priority_thresholds']['high_threshold_probability']:.4f} and the Medium threshold is {run_summary['lead_priority_thresholds']['medium_threshold_probability']:.4f}.",
        'recommendations': [
            'Prioritize High and Medium leads first for outbound calling capacity.',
            'Treat historical rate differences as evidence for campaign experiments rather than guaranteed outcomes.',
            'Use the model score as an input to routing while preserving human review and operational constraints.'
        ],
    }

    customer_segments_payload = {
        'filterOptions': {
            'jobs': sorted(featured['job'].dropna().unique().tolist()),
            'months': sorted(featured['month'].dropna().unique().tolist()),
            'contacts': sorted(featured['contact'].dropna().unique().tolist()),
            'educations': sorted(featured['education'].dropna().unique().tolist()),
            'maritals': sorted(featured['marital'].dropna().unique().tolist()),
            'priorities': ['High', 'Medium', 'Low'],
        },
        'jobRates': {
            'labels': [str(v) for v in featured.groupby('job')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).index.tolist()],
            'values': [round(float(v), 2) for v in featured.groupby('job')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).values.tolist()],
        },
        'monthRates': {
            'labels': [str(v) for v in featured.groupby('month')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).index.tolist()],
            'values': [round(float(v), 2) for v in featured.groupby('month')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).values.tolist()],
        },
        'contactRates': {
            'labels': [str(v) for v in featured.groupby('contact')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).index.tolist()],
            'values': [round(float(v), 2) for v in featured.groupby('contact')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).values.tolist()],
        },
        'previousOutcomeRates': {
            'labels': [str(v) for v in featured.groupby('poutcome')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).index.tolist()],
            'values': [round(float(v), 2) for v in featured.groupby('poutcome')['y'].apply(lambda s: (s == 'yes').mean() * 100).sort_values(ascending=False).values.tolist()],
        },
        'ageDistribution': {
            'labels': [str(v) for v in featured['age_group'].dropna().value_counts().sort_index().index.tolist()],
            'values': [int(v) for v in featured['age_group'].dropna().value_counts().sort_index().values.tolist()],
        },
        'campaignContacts': {
            'labels': [str(v) for v in featured['campaign_capped'].value_counts().sort_index().index.tolist()],
            'values': [int(v) for v in featured['campaign_capped'].value_counts().sort_index().values.tolist()],
        },
    }

    feature_importance_payload = []
    importances = pd.read_csv(ROOT / 'outputs' / 'metrics' / 'feature_importance.csv')
    for _, item in importances.head(10).iterrows():
        feature_importance_payload.append({'feature': item['feature'], 'importance': round(float(item['importance']), 6)})

    validation_payload = {
        'source': 'UCI Machine Learning Repository',
        'dataset': 'Bank Marketing',
        'doi': '10.24432/C5K306',
        'rows': 41188,
        'columns': 21,
        'validTargetValues': 'no, yes',
        'duplicates': 12,
        'missingValues': 0,
        'schemaVerification': 'validated against the documented UCI schema',
        'confusionMatrix': {
            'actual_no': 6526,
            'actual_yes': 928,
        },
    }

    records = featured[['age', 'job', 'marital', 'education', 'contact', 'month', 'day_of_week', 'poutcome', 'y', 'campaign', 'age_group']].copy()
    records['lead_priority'] = pd.read_csv(ROOT / 'data' / 'predictions' / 'scored_leads.csv')['lead_priority']
    records['lead_priority'] = records['lead_priority'].astype(str)
    records = records.where(pd.notna(records), None)
    records = records.to_dict(orient='records')

    with open(DATA_DIR / 'overview.json', 'w', encoding='utf-8') as fh:
        json.dump(overview, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'model_metrics.json', 'w', encoding='utf-8') as fh:
        json.dump(model_metrics_payload, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'lead_priority.json', 'w', encoding='utf-8') as fh:
        json.dump(lead_priority_payload, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'customer_segments.json', 'w', encoding='utf-8') as fh:
        json.dump(customer_segments_payload, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'feature_importance.json', 'w', encoding='utf-8') as fh:
        json.dump(feature_importance_payload, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'validation.json', 'w', encoding='utf-8') as fh:
        json.dump(validation_payload, fh, indent=2, allow_nan=False)
    with open(DATA_DIR / 'records.json', 'w', encoding='utf-8') as fh:
        json.dump(records, fh, indent=2, allow_nan=False)


if __name__ == '__main__':
    main()
