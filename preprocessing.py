import pandas as pd

# Load the dataset
df = pd.read_csv("DataCoSupplyChainDataset.csv")

# Check the original dataset size
print("Original shape:", df.shape)

# Check missing values
missing_values = df.isnull().sum()
print("\nColumns with missing values:")
print(missing_values[missing_values > 0])

# Remove columns with too much missing or unusable information
df = df.drop(columns=["Product Description", "Order Zipcode"])

# Replace blank Customer LName values with "Unknown"
df["Customer LName"] = df["Customer LName"].replace(r"^\s*$", "Unknown", regex=True)
df["Customer LName"] = df["Customer LName"].fillna("Unknown")

# Check for duplicate rows
duplicate_count = df.duplicated().sum()
print("\nDuplicate rows:", duplicate_count)

# Min-Max normalization of Sales per customer
min_value = df["Sales per customer"].min()
max_value = df["Sales per customer"].max()

df["Sales_per_customer_Normalized"] = (
    (df["Sales per customer"] - min_value)
    / (max_value - min_value)
)

# Convert shipping date to Date/Time
df["shipping date (DateOrders)"] = pd.to_datetime(
    df["shipping date (DateOrders)"],
    format="%m/%d/%Y %H:%M",
    errors="coerce"
)

# Display the cleaned dataset size
print("\nCleaned shape:", df.shape)
