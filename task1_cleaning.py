import pandas as pd

# 1. Load dataset
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx", sheet_name="Sales_Dataset")
print("Original shape:", df.shape)
print("Missing values before cleaning:\n", df.isnull().sum())

# 2. Data Cleaning
df_clean = df.copy()

# Convert Order_Date from text to datetime
df_clean["Order_Date"] = pd.to_datetime(df_clean["Order_Date"])

# Impute missing Age with median (41)
age_median = df_clean["Age"].median()
df_clean["Age"] = df_clean["Age"].fillna(age_median).astype(int)

# Impute missing City with 'Unknown'
df_clean["City"] = df_clean["City"].fillna("Unknown")

# Strip extra whitespace from text columns
text_cols = ["Order_ID", "Customer_ID", "Customer_Name", "Gender", "City", "Product", "Category"]
for col in text_cols:
    df_clean[col] = df_clean[col].astype(str).str.strip()

# 3. Feature Engineering
df_clean["Year"] = df_clean["Order_Date"].dt.year
df_clean["Month"] = df_clean["Order_Date"].dt.month
df_clean["Month_Name"] = df_clean["Order_Date"].dt.strftime("%b %Y")
df_clean["Age_Group"] = pd.cut(
    df_clean["Age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"],
)

# Flag duplicate Order_ID (ORD100050 appears 9 times across distinct orders)
df_clean["Is_Duplicate_Order_ID"] = df_clean["Order_ID"].duplicated(keep=False)

# Verify Total_Sales = Quantity * Unit_Price
calc_sales = (df_clean["Quantity"] * df_clean["Unit_Price"]).round(2)
mismatches = ((df_clean["Total_Sales"].round(2) - calc_sales).abs() > 0.01).sum()
print(f"Sales math mismatches: {mismatches}")

# 4. Export cleaned dataset
df_clean.to_csv("cleaned_sales_data.csv", index=False)
print("Saved cleaned_sales_data.csv | Final shape:", df_clean.shape)
