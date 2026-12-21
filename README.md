# apexplanet-data-analytics-task1
ApexPlanet Software Pvt. Ltd. — 60-Day Data Analytics Internship  
**Task 1: Data Immersion & Wrangling** (Dec 21 – Dec 30, 2026)

## Overview
This repository contains the Task 1 deliverables for the ApexPlanet sales dataset (`ApexPlanet_DataAnalytics_Dataset.xlsx`, 1,000 rows × 12 columns).

## Key Data Quality Issues Identified & Fixed
* **Missing Values:** Imputed 20 missing `Age` values with the median (`41`) and 13 missing `City` values with `Unknown`.
* **Duplicate `Order_ID`s:** Found 9 rows sharing `ORD100050`, but each belongs to a different customer, date, and product. Kept all valid rows and added an `Is_Duplicate_Order_ID` flag column.
* **Date Formatting:** Converted `Order_Date` from text to proper datetime (`YYYY-MM-DD`).
* **Sales Validation:** Verified `Total_Sales = Quantity × Unit_Price` with 0 mismatches.
* **Feature Engineering:** Added `Year`, `Month`, `Month_Name`, `Age_Group`, and `Is_Duplicate_Order_ID`.

## Files in This Repository
* `task1_cleaning.py` — Python/Pandas cleaning and feature engineering script
* `data_dictionary.md` — Column definitions, data types, and business relevance
* `cleaned_sales_data.csv` — Final analysis-ready dataset (1,000 rows × 17 columns)
