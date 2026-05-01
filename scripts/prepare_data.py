import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parents[1]
df = pd.read_csv(base / 'data/raw/marketing_funnel_data.csv')
df.to_csv(base / 'data/processed/cleaned_funnel_data.csv', index=False)
print('Processed file written to data/processed/cleaned_funnel_data.csv')
