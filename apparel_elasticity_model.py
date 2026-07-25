import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
import random

# ==========================================
# 1. THE APPAREL CATALOG & MARKET BASELINES
# ==========================================
apparel_catalog = {
    "Adidas": {
        "National": ["Japan (New Horizon Blue 26)", "Germany", "Argentina", "Spain"],
        "Club": ["Ajax", "Arsenal", "Real Madrid", "Bayern Munich", "Juventus"],
        "Base_Price_Replica": 6599,
        "Base_Price_Authentic": 10999,
        "Counterfeit_Price": 1499
    },
    "Nike": {
        "National": ["Brazil", "France", "England", "Netherlands"],
        "Club": ["FC Barcelona", "Paris Saint-Germain", "Chelsea"],
        "Base_Price_Replica": 5095,
        "Base_Price_Authentic": 8295,
        "Counterfeit_Price": 1299
    },
    "Puma": {
        "National": ["Portugal (Maritime Red/Green Lagoon)", "Morocco", "Senegal"],
        "Club": ["Manchester City", "AC Milan", "Borussia Dortmund"],
        "Base_Price_Replica": 5499, 
        "Base_Price_Authentic": 8999,
        "Counterfeit_Price": 1299
    },
    "Performax (Domestic)": {
        "National": ["India (Blue Tigers)"],
        "Club": ["Mumbai City FC", "Mohun Bagan"],
        "Base_Price_Replica": 1599,
        "Base_Price_Authentic": 2342,
        "Counterfeit_Price": 600
    }
}

cities = [
    {"City": "Bengaluru", "Tier": 1, "Counterfeit_Saturation": 0.35},
    {"City": "Mumbai", "Tier": 1, "Counterfeit_Saturation": 0.40},
    {"City": "Delhi", "Tier": 1, "Counterfeit_Saturation": 0.45},
    {"City": "Kolkata", "Tier": 2, "Counterfeit_Saturation": 0.70},
    {"City": "Guwahati", "Tier": 2, "Counterfeit_Saturation": 0.65}
]

# ==========================================
# 2. SYNTHETIC TRANSACTION GENERATION (2.5 LAKHS)
# ==========================================
print("Generating 2,50,000 synthetic e-commerce transactions...")
records = []
start_date = datetime(2025, 6, 1)  # 1 year timeline up to WC 2026
wc_kickoff = datetime(2026, 6, 11)

# Pre-extract catalog keys for faster loops
brands = list(apparel_catalog.keys())
tiers = ["Replica", "Authentic"]
categories = ["National", "Club"]

for i in range(250000):  # 2.5 Lakh records
    brand = random.choice(brands)
    tier = random.choice(tiers)
    
    category = random.choice(categories)
    if not apparel_catalog[brand][category]:
        category = "National"
    team = random.choice(apparel_catalog[brand][category])
    
    base_price = apparel_catalog[brand][f"Base_Price_{tier}"]
    discount = random.uniform(0, 0.40)
    offer_price = round(base_price * (1 - discount), 2)
    
    city_data = random.choice(cities)
    tx_date = start_date + timedelta(days=random.randint(0, 365))
    
    # Inject deliberate NULLs for ETL cleaning phase
    if random.random() < 0.015:
        city_data = {"City": np.nan, "Tier": np.nan, "Counterfeit_Saturation": np.nan}

    records.append({
        "Transaction_ID": f"TXN-{1000000 + i}",
        "Date": tx_date,
        "Brand": brand,
        "Team": team,
        "Kit_Tier": tier,
        "Base_Price_INR": base_price,
        "Simulated_Offer_Price_INR": offer_price,
        "City": city_data["City"],
        "City_Tier": city_data["Tier"],
        "Regional_Counterfeit_Saturation": city_data.get("Counterfeit_Saturation", np.nan)
    })

df = pd.DataFrame(records)

# ==========================================
# 3. ETL CLEANING & FEATURE ENGINEERING
# ==========================================
print("Processing ETL pipeline & Feature Engineering on 2.5 Lakh rows...")

# A. Clean Missing Values
df.dropna(subset=['City'], inplace=True)

# B. Engineer: Days Since Launch & Tournament Hype
df['Days_Since_Launch'] = (df['Date'] - start_date).dt.days
df['Days_Until_WC26'] = (wc_kickoff - df['Date']).dt.days

df['Tournament_Hype_Index'] = np.where(
    df['Days_Until_WC26'] > 0,
    np.clip(100 - (df['Days_Until_WC26'] / 3), 10, 100),
    100
)

# C. Vectorized Demand & Target Variable Calculation
price_ratio = df['Simulated_Offer_Price_INR'] / df['Base_Price_INR']
demand_multiplier = 1 + (1 - price_ratio) * 2
hype_multiplier = 1 + (df['Tournament_Hype_Index'] / 100)

# Counterfeit Cannibalization Logic
cannibalization = np.where(
    (df['City_Tier'] == 2) & (price_ratio > 0.8),
    1 - df['Regional_Counterfeit_Saturation'],
    1.0
)

base_demand = np.random.randint(1, 5, size=len(df))
df['Units_Sold'] = np.maximum(1, np.round(base_demand * demand_multiplier * hype_multiplier * cannibalization)).astype(int)
df['Total_Revenue_INR'] = df['Units_Sold'] * df['Simulated_Offer_Price_INR']

# ==========================================
# 4. STATISTICAL MODELING: PRICE ELASTICITY
# ==========================================
print("Training Log-Log Regression for Price Elasticity (PED)...")

elasticity_results = []
for brand in df['Brand'].unique():
    brand_data = df[df['Brand'] == brand]
    
    X = np.log(brand_data['Simulated_Offer_Price_INR']).values.reshape(-1, 1)
    y = np.log(brand_data['Units_Sold']).values
    
    model = LinearRegression()
    model.fit(X, y)
    
    ped_coefficient = model.coef_[0]
    elasticity_results.append({"Brand": brand, "PED_Coefficient": round(ped_coefficient, 3)})

df_elasticity = pd.DataFrame(elasticity_results)
print("\nElasticity Coefficients by Brand:")
print(df_elasticity.to_string(index=False))

# ==========================================
# 5. EXPORT FOR GOOGLE BIGQUERY
# ==========================================
df.to_csv("Cleaned_ECommerce_Apparel_Data_2.5L.csv", index=False)
df_elasticity.to_csv("Brand_Elasticity_Coefficients.csv", index=False)
print(f"\nPipeline Complete! {len(df):,} cleaned records exported to CSV.")
