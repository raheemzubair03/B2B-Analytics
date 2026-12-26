import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n_rows = 1500

channels = ['LinkedIn', 'Cold Email', 'WhatsApp', 'Upwork']
industries = ['E-Commerce', 'Healthcare', 'SaaS', 'Real Estate', 'Restaurants']
company_sizes = ['1-10', '11-50', '51-200', '200+']
services = ['Web Development', 'SEO', 'Digital Marketing', 'POS Software']

data = []
start_date = datetime(2026, 7, 1)

for i in range(1, n_rows + 1):
    lead_id = f"LD-{i:04d}"
    channel = np.random.choice(channels, p=[0.35, 0.35, 0.15, 0.15])
    industry = np.random.choice(industries)
    size = np.random.choice(company_sizes, p=[0.3, 0.4, 0.2, 0.1])
    service = np.random.choice(services)
    
    # Random date & time
    outreach_date = start_date + timedelta(days=random.randint(0, 150))
    day_of_week = outreach_date.strftime('%A')
    hour_sent = random.randint(8, 20)
    
    # Follow-ups sent
    follow_ups = np.random.choice([0, 1, 2, 3], p=[0.25, 0.35, 0.25, 0.15])
    
    # Realistic probabilities based on channel
    open_prob = {'LinkedIn': 0.72, 'Cold Email': 0.45, 'WhatsApp': 0.85, 'Upwork': 0.80}[channel]
    opened = 1 if random.random() < open_prob else 0
    
    replied = 0
    meeting_booked = 0
    deal_closed = 0
    deal_value = 0
    
    if opened:
        reply_base = {'LinkedIn': 0.28, 'Cold Email': 0.15, 'WhatsApp': 0.35, 'Upwork': 0.40}[channel]
        # Follow-ups slightly boost reply rate
        replied = 1 if random.random() < min(reply_base + (follow_ups * 0.05), 0.75) else 0
    
    if replied:
        meeting_booked = 1 if random.random() < 0.38 else 0
        
    if meeting_booked:
        deal_closed = 1 if random.random() < 0.30 else 0
        if deal_closed:
            deal_value = int(np.random.choice([350, 600, 1200, 2500, 4000]))

    # Add intentional messiness for data cleaning practice
    if random.random() < 0.03:
        industry = np.nan
    if random.random() < 0.04:
        channel = f" {channel.lower()} "

    data.append([
        lead_id, outreach_date.strftime('%Y-%m-%d'), day_of_week, hour_sent,
        channel, industry, size, service, follow_ups,
        opened, replied, meeting_booked, deal_closed, deal_value
    ])

columns = [
    'lead_id', 'outreach_date', 'day_of_week', 'hour_sent',
    'channel', 'industry', 'company_size', 'service_pitched', 'follow_ups',
    'opened', 'replied', 'meeting_booked', 'deal_closed', 'deal_value_usd'
]

df = pd.DataFrame(data, columns=columns)

# Add 20 duplicate rows intentionally
df = pd.concat([df, df.sample(20, random_state=42)], ignore_index=True)

df.to_csv('data/raw_outreach_leads.csv', index=False)
print("Dataset created successfully! Shape:", df.shape)