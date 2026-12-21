# Data Dictionary — ApexPlanet Sales Dataset (Task 1)

**Source File:** `ApexPlanet_DataAnalytics_Dataset.xlsx` (`Sales_Dataset` sheet)  
**Cleaned File:** `cleaned_sales_data.csv` (1,000 rows × 17 columns)  
**Date Range:** 2025-01-01 to 2026-01-01

| Column | Data Type | Description | Cleaning / Transformation Applied | Business Relevance |
| :--- | :--- | :--- | :--- | :--- |
| `Order_ID` | String | Unique order identifier | Stripped whitespace; flagged `ORD100050` (9 rows with distinct customers/dates) | Order tracking and deduplication |
| `Order_Date` | Date | Date the order was placed | Converted from text to datetime (`YYYY-MM-DD`) | Time-series and seasonal sales analysis |
| `Customer_ID` | String | Unique customer identifier | Stripped whitespace | Customer retention and repeat-purchase analysis |
| `Customer_Name` | String | Name of the customer | Stripped whitespace | Customer identification |
| `Age` | Integer | Customer age (18–65) | Imputed 20 missing values with median (`41`) | Demographic segmentation |
| `Gender` | String | Customer gender (`Male`, `Female`) | Stripped whitespace | Demographic breakdown |
| `City` | String | Customer city (8 cities + `Unknown`) | Imputed 13 missing values with `Unknown` | Regional sales performance |
| `Product` | String | Product purchased (6 unique products) | Stripped whitespace | Product-level revenue & demand |
| `Category` | String | Product category (5 unique categories) | Stripped whitespace | Category mix & inventory planning |
| `Quantity` | Integer | Units purchased per order (1–10) | Verified no nulls or negatives | Volume & basket-size analysis |
| `Unit_Price` | Float | Price per unit | Verified no nulls or negatives | Pricing strategy |
| `Total_Sales` | Float | Total order revenue (`Quantity × Unit_Price`) | Verified exact match with `Quantity × Unit_Price` (0 mismatches) | Core revenue KPI |
| `Year` | Integer | Extracted year of order *(engineered)* | Derived from `Order_Date` | Year-over-year comparison |
| `Month` | Integer | Extracted month number 1–12 *(engineered)* | Derived from `Order_Date` | Monthly trend sorting |
| `Month_Name` | String | Month & year label e.g. `Jan 2025` *(engineered)* | Derived from `Order_Date` | Dashboard chart labels |
| `Age_Group` | Category | Age bucket (`18-25` to `56-65`) *(engineered)* | Binned from `Age` | Customer segmentation |
| `Is_Duplicate_Order_ID` | Boolean | `True` if `Order_ID` appears more than once *(engineered)* | Flagged 9 `ORD100050` rows | Data quality audit trail |
