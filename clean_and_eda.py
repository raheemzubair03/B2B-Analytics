import pandas as pd
import numpy as np

df = pd.read_csv('data/raw_outreach_leads.csv')
print("Raw shape:", df.shape)

print("\nMissing values before:")
print(df.isnull().sum()[df.isnull().sum() > 0])
print("Exact duplicate rows:", df.duplicated().sum())
print("Raw channel values:", df['channel'].unique())

df_clean = df.drop_duplicates().copy()

df_clean['channel'] = df_clean['channel'].astype(str).str.strip().str.title()
channel_map = {'Cold Email': 'Cold Email', 'Linkedin': 'LinkedIn', 'Whatsapp': 'WhatsApp', 'Upwork': 'Upwork'}
df_clean['channel'] = df_clean['channel'].replace(channel_map)

df_clean['industry'] = df_clean['industry'].fillna('Unknown')

df_clean['outreach_date'] = pd.to_datetime(df_clean['outreach_date'])
df_clean['day_of_week'] = df_clean['outreach_date'].dt.day_name()

df_clean.loc[df_clean['opened'] == 0, ['replied', 'meeting_booked', 'deal_closed', 'deal_value_usd']] = 0
df_clean.loc[df_clean['replied'] == 0, ['meeting_booked', 'deal_closed', 'deal_value_usd']] = 0
df_clean.loc[df_clean['meeting_booked'] == 0, ['deal_closed', 'deal_value_usd']] = 0
df_clean.loc[df_clean['deal_closed'] == 0, 'deal_value_usd'] = 0

df_clean.to_csv('data/cleaned_outreach_leads.csv', index=False)
print("\nCleaned shape:", df_clean.shape)
print("Saved: data/cleaned_outreach_leads.csv")

summary = df_clean.groupby('channel').agg(
    leads=('lead_id', 'count'),
    opens=('opened', 'sum'),
    replies=('replied', 'sum'),
    meetings=('meeting_booked', 'sum'),
    deals=('deal_closed', 'sum'),
    revenue_usd=('deal_value_usd', 'sum')
).reset_index()

summary['open_rate_%'] = (summary['opens'] / summary['leads'] * 100).round(1)
summary['reply_rate_%'] = (summary['replies'] / summary['opens'].replace(0, np.nan) * 100).round(1)
summary['close_rate_%'] = (summary['deals'] / summary['leads'] * 100).round(2)
summary['rev_per_lead_usd'] = (summary['revenue_usd'] / summary['leads']).round(2)

print("\nChannel Funnel Summary:")
print(summary.sort_values('revenue_usd', ascending=False).to_string(index=False))
