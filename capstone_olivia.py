"""
ISM2411 Capstone - Accounting Analysis
Author: Olivia Wilson
Dataset: Accounts Payable Ledger
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. LOAD THE DATA
DATA_FILE = "data/capstone_accounting (1).csv"
df = pd.read_csv(DATA_FILE)

# 2. INSPECT THE RAW DATA
print("Original dataset shape:")
print(df.shape)

print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDescriptive statistics:")
print(df.describe())

# 3. CLEAN THE DATA

# Convert invoice dates to datetime
df["Invoice Date"] = pd.to_datetime(df["Invoice Date"], errors="coerce")

# Convert amount to numeric
df["Amount"] = (
    df["Amount"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# Standardize expense category names
df["Expense Category"] = (
    df["Expense Category"]
    .str.strip()
    .str.lower()
    .replace({
        "sofware": "software",
        "office suplies": "office supplies"
    })
    .str.title()
)

# Check for missing values after conversion
print("\nMissing values after conversion:")
print(df.isnull().sum())

# Check unusual payment times
print("\nDays to pay summary:")
print(df["Days To Pay"].describe())

# 4. INVESTIGATE UNUSUAL VALUES

print("\nInvalid or missing invoice dates:")
print(df[df["Invoice Date"].isna()].head(10))

print("\nInvoices with unusually high payment times:")
print(df[df["Days To Pay"] > 365][
    ["Invoice Number", "Vendor", "Days To Pay"]
].head(20))

print("\nAmount summary:")
print(df["Amount"].describe())

# 5. FINALIZE CLEANING

# Fill missing departments
df["Department"] = df["Department"].fillna("Unknown")

# Replace unrealistic payment times
df.loc[df["Days To Pay"] > 365, "Days To Pay"] = pd.NA

# Remove rows with missing or invalid amounts
df = df.dropna(subset=["Amount"])

# Check the cleaned dataset
print("\nCleaned dataset shape:")
print(df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

# 6. DERIVED COLUMNS

# Group invoices by payment speed
df["Payment Speed"] = pd.cut(
    df["Days To Pay"],
    bins=[-1, 30, 60, float("inf")],
    labels=["Fast (30 days or less)", "Medium (31-60 days)", "Slow (over 60 days)"]
)

print("\nInvoices by payment speed:")
print(df["Payment Speed"].value_counts())

# 7. DESCRIPTIVE SUMMARY

print("\nTotal invoice amount:")
print(df["Amount"].sum())

print("\nAverage invoice amount:")
print(df["Amount"].mean())

print("\nTotal amount by department:")
print(df.groupby("Department")["Amount"].sum().sort_values(ascending=False))

print("\nAverage payment time by department:")
print(df.groupby("Department")["Days To Pay"].mean().sort_values(ascending=False))

print("\nTotal amount by expense category:")
print(df.groupby("Expense Category")["Amount"].sum().sort_values(ascending=False))

# 8. BUSINESS QUESTION 1 - SPENDING BY CATEGORY

category_totals = df.groupby("Expense Category")["Amount"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
category_totals.plot(kind="bar")

plt.title("Total Invoice Spending by Expense Category")
plt.xlabel("Expense Category")
plt.ylabel("Total Spending ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("charts/spending_by_category.png")
plt.close()

# 9. BUSINESS QUESTION 2 - PAYMENT TIME BY DEPARTMENT

department_payment = df.groupby("Department")["Days To Pay"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
department_payment.plot(kind="bar")

plt.title("Average Invoice Payment Time by Department")
plt.xlabel("Department")
plt.ylabel("Average Days to Pay")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("charts/payment_time_by_department.png")
plt.close()

# SAVE CLEAN DATA
df.to_csv("data/clean_data.csv", index=False)

print("\nCleaned data saved successfully!")

# BUSINESS QUESTION 3 - WHICH VENDORS HAVE THE MOST INVOICES?

vendor_counts = df["Vendor"].value_counts().head(10)
print("\nTop 10 vendors by number of invoices:")
print(vendor_counts)

plt.figure(figsize=(10, 6))
vendor_counts.plot(kind="bar")
plt.title("Top 10 Vendors by Number of Invoices")
plt.xlabel("Vendor")
plt.ylabel("Number of Invoices")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/top_vendors_by_invoices.png")
plt.show()

# BUSINESS QUESTION 4 - HOW MANY INVOICES DOES EACH DEPARTMENT SUBMIT?

department_counts = df["Department"].value_counts()
print("\nNumber of invoices by department:")
print(department_counts)

plt.figure(figsize=(10, 6))
department_counts.plot(kind="bar")
plt.title("Number of Invoices by Department")
plt.xlabel("Department")
plt.ylabel("Number of Invoices")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/invoices_by_department.png")
plt.show()