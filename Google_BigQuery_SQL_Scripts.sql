SELECT 
    t.Transaction_ID,
    t.Date,
    t.Brand,
    t.Team,
    t.Kit_Tier,
    t.Base_Price_INR,
    t.Simulated_Offer_Price_INR,
    t.City,
    t.City_Tier,
    t.Regional_Counterfeit_Saturation,
    t.Days_Since_Launch,
    t.Days_Until_WC26,
    t.Tournament_Hype_Index,
    t.Units_Sold,
    t.Total_Revenue_INR,
    e.PED_Coefficient,
    
    -- Counterfeit Risk Level Flag
    CASE 
        WHEN t.City_Tier = 2 AND (t.Simulated_Offer_Price_INR / t.Base_Price_INR) > 0.85 THEN 'Critical Risk'
        WHEN t.City_Tier = 1 AND (t.Simulated_Offer_Price_INR / t.Base_Price_INR) > 0.90 THEN 'High Risk'
        ELSE 'Manageable'
    END AS Counterfeit_Risk_Level,

    -- Discount Percentage
    ROUND(1 - (t.Simulated_Offer_Price_INR / t.Base_Price_INR), 2) AS Discount_Percentage

FROM 
    `sports-retail-analytics-2026.apparel_data.ecommerce_transactions` t
LEFT JOIN 
    `sports-retail-analytics-2026.apparel_data.brand_elasticity` e
ON 
    t.Brand = e.Brand;