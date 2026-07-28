# 2026 World Cup Apparel Analytics Dashboard

### Dashboard Link: https://app.powerbi.com/groups/c258a67c-c856-4b2b-9687-08d74caa41de/reports/15c68886-3272-4e69-8cee-976e0e741663/4c0be914076de40d0360?experience=power-bi

# Problem Statement

This dashboard helps sports retail organizations and brand stakeholders analyze global apparel performance, inventory efficiency, and regional market penetration by providing interactive visualizations of synthetic sales and demographic data. It enables users to monitor revenue trends, evaluate counterfeit saturation risk, analyze Authentic vs. Replica tier performance across different teams, and identify key geographic markets.

The dashboard provides comprehensive insights into total revenue, cumulative units sold, brand dominance, counterfeit risk segmentation, and daily sales momentum. These insights help retail operators make data-driven decisions, assess inventory strategies, and improve overall supply chain management for the 2026 World Cup.

Interactive filters allow users to explore sales data based on specific brands and dynamic regional selections.

---
## Technologies Used

- Python (Pandas, Matplotlib, Seaborn for EDA & Data Generation)
- Google BigQuery
- Power BI Desktop
- Power Query Editor
- DAX
- Power BI Service
---

## Architecture

```text
Python Script (01_eda_and_generation.py)
    │
    ▼
CSV Dataset
    │
    ▼
Google BigQuery
    │
    ▼
Power BI Desktop
    │
    ▼
Power Query Editor
    │
    ▼
DAX Measures (Iterators & Time Intelligence)
    │
    ▼
Interactive Dashboard (Custom Dark UI)
    │
    ▼
Power BI Service
```
---

## Steps Followed

- Step 1 : Utilized Python (Pandas) to generate synthetic transactional retail data modeling global soccer apparel sales.

- Step 2 : Executed Exploratory Data Analysis (EDA) using Matplotlib and Seaborn for outlier detection and demand feature engineering.

- Step 3 : Connected and authenticated Python scripts with Google Cloud infrastructure.

- Step 4 : Ingested the generated apparel dataset directly into Google BigQuery tables.

- Step 5 : Connected Google BigQuery to Power BI Desktop using the native BigQuery connector.

- Step 6 : Opened Power Query Editor and performed data type formatting and final transformations.

- Step 7 : Built the data model by creating the required relationships between dimensional (Teams, Geography, Brands) and fact (Sales) tables.

- Step 8 : Created DAX measures including:
  
  (a) Total Revenue (₹ 5.11bn)
  
  (b) Total Units Sold (1M)

  (c) Counterfeit Risk Averages

  (d) Kit Tier Splits (Authentic vs Replica)

- Step 9 : Designed a custom dark-themed UI with consistent broadcast-style backgrounds and neon accents.

- Step 10 : Designed the Executive Overview dashboard to analyze revenue momentum, brand market share, and top-level KPIs.
  
- Step 11 : Developed the Deep Dive dashboard to analyze kit tier performance, team-specific revenue, and high-risk counterfeit regions.
  
- Step 12 : Built the Geo Footprint dashboard to monitor spatial demand mapping and brand dominance by city.
  
- Step 13 : Added interactive filtering (Brand Slicers) and seamless page navigation controls to enable dynamic analysis.
  
- Step 14 : Published the report to Power BI Service.
  
---

# Snapshot of Dashboard (Power BI Service)

<img width="1918" height="920" alt="PowerBI_Service" src="https://github.com/user-attachments/assets/e23e48ab-802a-47e7-bf4c-bc4139de3570" />




---

# Report Snapshot (Power BI Desktop)

## Executive Overview

<img width="1918" height="795" alt="PowerBI_Desktop_Executive_Overview" src="https://github.com/user-attachments/assets/335df1f2-5f6b-4477-98ec-615e957c3985" />




---

## Deep Dive

<img width="1918" height="827" alt="PowerBI_Desktop_Deep_Dive" src="https://github.com/user-attachments/assets/c42062f6-38dd-41e7-b059-3dfd8fc982fe" />




---

## Geo Footprint

<img width="1918" height="797" alt="PowerBI_Desktop_Geo_Footprint" src="https://github.com/user-attachments/assets/c454c2a7-e814-4972-85ee-5a9c5f16f025" />



---

# Report PDF

If you do not have Power BI Desktop installed, you can view the complete dashboard report in PDF format.

📄 **2026 World Cup Apparel Analytics Dashboard Report**

[Download Report PDF]([2026_World_Cup_Apparel_Analytics.pdf](https://github.com/user-attachments/files/30447725/2026_World_Cup_Apparel_Analytics.pdf)
)


---


# Insights

A three-page interactive report was created in Power BI Desktop and published to Power BI Service.

Following inferences can be drawn from the dashboard;

## [1] Executive Overview

### Top-Level Network KPIs
The dashboard tracks high-level retail and financial metrics including:
- Total Revenue (₹ 5.11bn)
- Total Units Sold (1M)
- Japan WC26 Home Revenue (₹ 232.03M)
- Puma Portugal Home Revenue (₹ 246.99M)
This provides stakeholders with an immediate pulse on global retail performance.

### Revenue by Brand
Market share is analyzed between:
- Adidas (35.72%)
- Puma (29.24%)
- Nike (27.07%)
- Performax Domestic (7.98%)
This breakdown helps business strategy teams understand customer brand preferences leading into the tournament.

### Revenue Momentum
A time-series line chart tracking monthly sales velocity (Jan - Dec), identifying peak purchasing windows and seasonal demand spikes ahead of the World Cup.


---

## [2] Deep Dive

### Revenue by Kit Tier
A custom matrix evaluates Authentic vs. Replica revenue performance across key teams. This visual helps operators quickly identify which fanbases (e.g., Ajax, Arsenal, Senegal, Netherlands) over-index on premium authentic jerseys versus standard replicas.

### Counterfeit Risk Analysis
The dashboard flags the most high-risk markets by mapping average counterfeit saturation against total revenue. Threat levels are categorized by neon markers:
- Critical Risk (Red)
- High Risk (Yellow)
- Manageable (Cyan)
This allows regional brand managers to prioritize asset protection and legal enforcement.

---

## [3] Geo Footprint

### Revenue by City
A regional Treemap visualizes total sales volume across major urban centers (Delhi, Mumbai, Bengaluru, Kolkata, Guwahati). This enables highly targeted local marketing and inventory distribution.

### Brand Dominance by City
A custom-spaced Ribbon Chart tracks the fluctuating market share of Adidas, Nike, Puma, and Performax across different cities. This highlights regional brand strongholds and areas requiring competitive pricing adjustments.

---

## [4] Interactive Analysis

The report enables dynamic exploration using interactive Power BI visuals.

Users can analyze retail performance by applying global Brand filters (Adidas, Nike, Puma, Performax) and exploring relationships between team-specific revenue, geographic demand, and counterfeit risks. The streamlined architecture ensures seamless navigation during deep-dive data discovery.

---

## [5] Business Insights

The dashboard helps Sports Apparel and Retail organizations to:

- Monitor overall global sales and brand market share.
- Track revenue momentum over multiple months leading up to the 2026 World Cup.
- Analyze fan purchasing behavior based on Authentic vs. Replica kit tiers.
- Evaluate asset protection strategies by mapping counterfeit saturation across different territories.
- Compare brand dominance and regional demand across major urban hubs.
- Support data-driven inventory procurement and supply chain management decisions.

The dashboard provides a comprehensive overview of retail operations, product tiering, and market risks, enabling better strategic decision-making for sports brands.

---

# Dashboard Features

The dashboard includes the following interactive features:

- Custom enterprise-grade Dark UI (Stadium Broadcast theme) with smoked-glass panels.
- Dynamic filtering across major sports brands.
- Advanced DAX modeling for complex revenue and risk metrics.
- High-contrast visual threat mapping for counterfeit detection.
- Multi-page report navigation (Executive Overview, Deep Dive, Geo Footprint).

---

# Business Value

This dashboard helps Sports Apparel and Retail organizations to:

- Monitor global retail financial performance.
- Identify geographic demand and brand dominance trends.
- Evaluate revenue splits across product tiers (Authentic/Replica).
- Understand counterfeit threats and map them geographically.
- Improve decision-making using cloud-scaled data pipelines and insights.

---

# Files Included

This repository contains:

- 2026_World_Cup_Apparel_Analytics.pbix (Power BI Dashboard)
- 2026_World_Cup_Apparel_Analytics.pdf (Power BI Report)
- 01_apparel_data_gen.py (Python Data Generation & EDA Script)
- Google_BigQuery_SQL_Scripts.sql (Cloud data warehouse scripts)
- /images/
- Dataset
- README.md

---



# How to Use

1. Clone this repository.

```
git clone https://github.com/uddipta089/2026-World-Cup-Apparel-Analytics
```

2. Run the 01_apparel_data_gen.py script to generate the synthetic dataset and EDA charts.

3. Upload the generated dataset directly into Google BigQuery.

4. Open the Power BI (.pbix) file.

5. Update the Google BigQuery connection parameters if required.

6. Refresh the dataset.

7. Explore the interactive dashboards.


---

# Dashboard Link

Power BI Service

[2026_World_Cup_Apparel_Analytics Dashboard](https://app.powerbi.com/groups/c258a67c-c856-4b2b-9687-08d74caa41de/reports/15c68886-3272-4e69-8cee-976e0e741663/4c0be914076de40d0360?experience=power-bi)

---

# Project Report

📄 **Download Dashboard Report**

[2026_World_Cup_Apparel_Analytics Report]([2026_World_Cup_Apparel_Analytics.pdf](https://github.com/user-attachments/files/30448308/2026_World_Cup_Apparel_Analytics.pdf)
)


---

# GitHub Repository

[2026_World_Cup_Apparel_Analytics Dashboard](https://github.com/uddipta089/2026-World-Cup-Apparel-Analytics)

---

# Dataset

[Cleaned_ECommerce_Apparel_Data_2.5L.zip](https://github.com/user-attachments/files/30448353/Cleaned_ECommerce_Apparel_Data_2.5L.zip)
[Brand_Elasticity_Coefficients.csv](https://github.com/user-attachments/files/30448352/Brand_Elasticity_Coefficients.csv)





---

# Author

**Uddipta Pathak**

LinkedIn:
[Uddipta Pathak](https://www.linkedin.com/in/uddipta-pathak-144272335/?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BxGYUjRMARu6n%2BFP6WvNvHA%3D%3D)

GitHub:
[uddipta089](https://github.com/uddipta089)

Email:
<uddiptapathak0831@gmail.com>

---

# Acknowledgements

This project demonstrates practical implementation of:

- Google BigQuery Data Warehousing
- Python (Pandas/Seaborn)
- Power BI & Power Query Editor
- DAX & Data Modeling
- UI/UX Design for Analytics

---

# Future Improvements

- Real-time Point-of-Sale (POS) data ingestion.
- Automated dashboard refresh via Power BI Gateway.
- Predictive demand forecasting for the World Cup using Machine Learning.
- Integration with live supply chain API endpoints.

---
