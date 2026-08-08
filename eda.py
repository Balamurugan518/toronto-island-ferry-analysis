import pandas as pd
import matplotlib.pyplot as plt
import os

print("====================================")
print(" TORONTO ISLAND FERRY - DATA ANALYSIS")
print("====================================")

# ------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------

df = pd.read_csv("Toronto Island Ferry Tickets.csv")

print("\nDataset loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ------------------------------------------------
# 2. CLEAN COLUMN NAMES
# ------------------------------------------------

df.columns = df.columns.str.strip()

# Convert Timestamp
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# ------------------------------------------------
# 3. CREATE TIME FEATURES
# ------------------------------------------------

df["Year"] = df["Timestamp"].dt.year
df["Month"] = df["Timestamp"].dt.month_name()
df["Day"] = df["Timestamp"].dt.day_name()
df["Hour"] = df["Timestamp"].dt.hour

# Weekend indicator
df["Weekend"] = df["Timestamp"].dt.dayofweek >= 5

# Total activity
df["Total Activity"] = (
    df["Redemption Count"] + df["Sales Count"]
)

# Redemption ratio
df["Redemption Ratio"] = (
    df["Redemption Count"] /
    df["Sales Count"].replace(0, pd.NA)
)

# ------------------------------------------------
# 4. BASIC INFORMATION
# ------------------------------------------------

print("\n========== BASIC INFORMATION ==========")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nData types:")
print(df.dtypes)

# ------------------------------------------------
# 5. MISSING VALUES
# ------------------------------------------------

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

# ------------------------------------------------
# 6. DUPLICATES
# ------------------------------------------------

print("\n========== DUPLICATES ==========")

print("Duplicate rows:", df.duplicated().sum())

# ------------------------------------------------
# 7. STATISTICAL SUMMARY
# ------------------------------------------------

print("\n========== STATISTICAL SUMMARY ==========")

print(df.describe())

# ------------------------------------------------
# 8. TOTAL SALES AND REDEMPTIONS
# ------------------------------------------------

total_sales = df["Sales Count"].sum()
total_redemptions = df["Redemption Count"].sum()
total_activity = df["Total Activity"].sum()

print("\n========== OVERALL RESULTS ==========")

print("Total Sales:", total_sales)
print("Total Redemptions:", total_redemptions)
print("Total Activity:", total_activity)

# ------------------------------------------------
# 9. HOURLY ANALYSIS
# ------------------------------------------------

hourly = (
    df.groupby("Hour")["Total Activity"]
    .mean()
    .sort_values(ascending=False)
)

print("\n========== TOP 5 BUSIEST HOURS ==========")
print(hourly.head(5))

# ------------------------------------------------
# 10. DAILY ANALYSIS
# ------------------------------------------------

daily = (
    df.groupby("Day")["Total Activity"]
    .mean()
    .sort_values(ascending=False)
)

print("\n========== ACTIVITY BY DAY ==========")
print(daily)

# ------------------------------------------------
# 11. WEEKEND VS WEEKDAY
# ------------------------------------------------

weekend_analysis = (
    df.groupby("Weekend")["Total Activity"]
    .mean()
)

print("\n========== WEEKDAY VS WEEKEND ==========")
print(weekend_analysis)

# ------------------------------------------------
# 12. SALES BY HOUR
# ------------------------------------------------

sales_hour = (
    df.groupby("Hour")["Sales Count"]
    .mean()
    .sort_values(ascending=False)
)

print("\n========== TOP SALES HOURS ==========")
print(sales_hour.head(5))

# ------------------------------------------------
# 13. REDEMPTION BY HOUR
# ------------------------------------------------

redemption_hour = (
    df.groupby("Hour")["Redemption Count"]
    .mean()
    .sort_values(ascending=False)
)

print("\n========== TOP REDEMPTION HOURS ==========")
print(redemption_hour.head(5))

# ------------------------------------------------
# 14. CORRELATION
# ------------------------------------------------

print("\n========== CORRELATION ==========")

print(
    df[[
        "Sales Count",
        "Redemption Count",
        "Total Activity"
    ]].corr()
)

# ------------------------------------------------
# 15. CREATE OUTPUT FOLDER
# ------------------------------------------------

os.makedirs("Outputs", exist_ok=True)

# ------------------------------------------------
# 16. GRAPH 1 - ACTIVITY BY HOUR
# ------------------------------------------------

plt.figure(figsize=(10, 5))

plt.bar(
    hourly.index,
    hourly.values
)

plt.title("Average Ferry Activity by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Total Activity")
plt.xticks(range(24))

plt.tight_layout()

plt.savefig("Outputs/activity_by_hour.png")
plt.show()

# ------------------------------------------------
# 17. GRAPH 2 - SALES BY HOUR
# ------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    sales_hour.sort_index()
)

plt.title("Average Sales by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Sales")
plt.xticks(range(24))

plt.grid(True)

plt.tight_layout()

plt.savefig("Outputs/sales_by_hour.png")
plt.show()

# ------------------------------------------------
# 18. GRAPH 3 - REDEMPTIONS BY HOUR
# ------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    redemption_hour.sort_index()
)

plt.title("Average Redemptions by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Redemptions")
plt.xticks(range(24))

plt.grid(True)

plt.tight_layout()

plt.savefig("Outputs/redemptions_by_hour.png")
plt.show()

# ------------------------------------------------
# 19. GRAPH 4 - SALES VS REDEMPTIONS
# ------------------------------------------------

plt.figure(figsize=(8, 6))

plt.scatter(
    df["Sales Count"],
    df["Redemption Count"],
    alpha=0.3
)

plt.title("Sales vs Redemption Count")
plt.xlabel("Sales Count")
plt.ylabel("Redemption Count")

plt.tight_layout()

plt.savefig("Outputs/sales_vs_redemptions.png")
plt.show()

# ------------------------------------------------
# 20. GRAPH 5 - ACTIVITY BY DAY
# ------------------------------------------------

plt.figure(figsize=(10, 5))

daily.plot(kind="bar")

plt.title("Average Ferry Activity by Day")
plt.xlabel("Day")
plt.ylabel("Average Total Activity")

plt.tight_layout()

plt.savefig("Outputs/activity_by_day.png")
plt.show()

# ------------------------------------------------
# 21. SAVE CLEAN DATA
# ------------------------------------------------

df.to_csv(
    "Outputs/cleaned_ferry_data.csv",
    index=False
)

print("\n====================================")
print(" PROJECT ANALYSIS COMPLETED!")
print("====================================")

print("\nFiles created inside Outputs folder:")
print("1. activity_by_hour.png")
print("2. sales_by_hour.png")
print("3. redemptions_by_hour.png")
print("4. sales_vs_redemptions.png")
print("5. activity_by_day.png")
print("6. cleaned_ferry_data.csv")

print("\nFinal important finding:")
print("Busiest hours:")
print(hourly.head(5))

import streamlit as st

st.title("🚢 Toronto Island Ferry Ticket Analysis")

st.write("Exploratory data analysis of Toronto Island Ferry ticket activity using Python, Pandas and Matplotlib.")

st.subheader("Key Findings")
st.write("• Weekend activity is higher than weekday activity.")
st.write("• The busiest period is around midday, especially 11 AM to 3 PM.")
st.write("• Sales and redemptions have a strong positive relationship.")

st.subheader("Analysis Visualizations")

st.image("Outputs/activity_by_day.png", caption="Average Ferry Activity by Day")
st.image("Outputs/activity_by_hour.png", caption="Average Ferry Activity by Hour")
st.image("Outputs/sales_by_hour.png", caption="Average Sales by Hour")
st.image("Outputs/redemptions_by_hour.png", caption="Average Redemptions by Hour")
st.image("Outputs/sales_vs_redemptions.png", caption="Sales vs Redemptions")
