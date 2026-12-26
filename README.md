# B2B Cold Outreach & Lead Funnel Analytics

## Problem Statement
B2B outreach teams often track raw volume (emails/messages sent) instead of stage-by-stage conversion and revenue per lead. This project audits, cleans, queries, and visualizes a 1,500-lead multi-channel outreach funnel (LinkedIn, Cold Email, WhatsApp, Upwork).

## Project Structure
- `generate_data.py` — Generates synthetic raw outreach data with realistic messiness
- `clean_and_eda.py` — Deduplicates, normalizes channels, enforces funnel logic, exports `data/cleaned_outreach_leads.csv`
- `make_charts.py` — Exports portfolio charts to `reports/`
- `sql/funnel_queries.sql` — Funnel KPI, channel efficiency, and follow-up queries
- `data/` — Raw and cleaned CSV datasets

## Visuals
![Revenue per Lead by Channel](reports/01_revenue_per_lead_by_channel.png)
![Reply Rate by Follow-Ups](reports/02_reply_rate_by_followups.png)
![Revenue by Industry](reports/03_revenue_by_industry.png)

## Data Quality & Methodology
- Removed exact duplicate rows and standardized casing/whitespace in `channel`
- Imputed missing `industry` values as `Unknown` for transparent auditability
- Enforced downstream funnel consistency so replies/meetings/deals never exceed upstream counts

## Key Findings
- **Total Funnel:** 1,500 cleaned leads generated 47 closed deals and **$84,400** in revenue (3.13% overall close rate).
- **Best Revenue per Lead:** **WhatsApp** led all channels at **$101.70/lead** ($23,900 across 235 leads; 5.96% close rate).
- **Highest Engagement:** **Upwork** posted the strongest reply rate (**46.6%**) and **$99.51/lead** ($20,500 across 206 leads).
- **Biggest Bottleneck:** **Cold Email** had the highest volume (536 leads) but the weakest conversion (42.2% open rate, 1.31% close rate, $33.49/lead).

## Recommendations
- Shift prospecting budget and SDR follow-up priority toward **WhatsApp** and **Upwork** for higher revenue per lead.
- Audit **Cold Email** deliverability, subject lines, and ICP targeting before scaling volume further.
