import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs('reports', exist_ok=True)
df = pd.read_csv('data/cleaned_outreach_leads.csv')

plt.style.use('default')

# Chart 1: Revenue per Lead by Channel
ch = df.groupby('channel').agg(
    leads=('lead_id', 'count'),
    revenue=('deal_value_usd', 'sum')
).reset_index()
ch['rev_per_lead'] = ch['revenue'] / ch['leads']
ch = ch.sort_values('rev_per_lead', ascending=True)

plt.figure(figsize=(8, 4.5))
plt.barh(ch['channel'], ch['rev_per_lead'])
plt.title('Revenue per Lead by Outreach Channel (USD)')
plt.xlabel('Revenue per Lead (USD)')
plt.tight_layout()
plt.savefig('reports/01_revenue_per_lead_by_channel.png', dpi=200)
plt.close()

# Chart 2: Reply Rate by Follow-up Count
fu = df.groupby('follow_ups').agg(
    leads=('lead_id', 'count'),
    replies=('replied', 'sum')
).reset_index()
fu['reply_rate_pct'] = fu['replies'] / fu['leads'] * 100

plt.figure(figsize=(8, 4.5))
plt.plot(fu['follow_ups'], fu['reply_rate_pct'], marker='o')
plt.title('Reply Rate vs. Number of Follow-Ups')
plt.xlabel('Follow-Ups Sent')
plt.ylabel('Reply Rate (%)')
plt.xticks(fu['follow_ups'])
plt.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.savefig('reports/02_reply_rate_by_followups.png', dpi=200)
plt.close()

# Chart 3: Revenue by Industry
ind = df.groupby('industry')['deal_value_usd'].sum().sort_values(ascending=True)

plt.figure(figsize=(8, 4.5))
plt.barh(ind.index, ind.values)
plt.title('Total Closed Revenue by Industry (USD)')
plt.xlabel('Revenue (USD)')
plt.tight_layout()
plt.savefig('reports/03_revenue_by_industry.png', dpi=200)
plt.close()

print("Saved 3 charts in reports/")
