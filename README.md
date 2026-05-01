# FUTURE_DS_03 — Marketing Funnel & Conversion Performance Analysis

## Overview
This project analyzes a marketing funnel to identify conversion drop-offs, channel performance, and opportunities to improve lead-to-customer conversion.

## Objective
To understand how users move from visitors to leads to customers, and to identify the most effective ways to improve conversion rates.

## Tools Used
- Power BI for dashboarding and stakeholder reporting
- Excel for data cleaning and preparation

## Dataset
Synthetic/anonymized funnel data representing a real marketing scenario.

## Repository Structure
- `data/` → raw and processed data files
- `powerbi/` → Power BI build notes and DAX measures
- `outputs/` → charts and report assets
- `insights/` → executive summary, recommendations, and LinkedIn post draft

## Dashboard Pages
1. Funnel Overview
2. Channel Performance
3. Campaign & Conversion Analysis
4. Drop-off Analysis

## Key Metrics
- Total Visitors: 1,200
- Total Leads: 264
- Total Qualified Leads: 95
- Total Customers: 21
- Overall Conversion Rate: 1.8%
- Total Revenue: ₹4,179

## Key Insights
- Visitor → Lead is the biggest drop-off point.
- Referral has the strongest lead quality.
- Organic Search has the weakest lead-to-customer conversion.
- Campaign C is the top-performing campaign.
- Traffic quality matters more than traffic volume.

## Recommendations
- Improve the Visitor → Lead stage with better landing pages and CTAs.
- Reallocate budget toward high-converting channels.
- Review and pause weak campaigns.
- Use retargeting to recover drop-offs.
- Track funnel KPIs weekly.

## Notes
The Power BI dashboard can be built by importing `data/processed/cleaned_funnel_data.csv` and applying the DAX measures in `powerbi/dax_measures.md`.

## Deliverables
- Power BI dashboard
- Funnel analysis report
- Dashboard screenshots
- Key insights and recommendations
