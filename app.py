# Imports
import pandas as pd       # pandas: used to read the Excel file and group data
import streamlit as st    # streamlit: builds the web interface

# 1. Load the data
# read_excel opens the .xlsx file and returns a DataFrame (a table in memory).
# The file must be in the same folder as this script.
df = pd.read_excel("sellers.xlsx")

# Create an extra "FULL NAME" column by joining NAME + LASTNAME.
# This makes it easier to show and pick a vendor later.
df["FULL NAME"] = df["NAME"] + " " + df["LASTNAME"]

# 2. Page title
# st.title displays a big heading at the top of the page.
st.title("Sellers Dashboard")

# 3. Region filter + filtered table
st.header("Sellers table (filter by Region)")

# Get the list of unique regions from the REGION column, sorted alphabetically.
regions = sorted(df["REGION"].unique())

# st.selectbox shows a dropdown. We add "All" so the user can also see everything.
selected_region = st.selectbox("Choose a region:", ["All"] + regions)

# If "All" is selected, show the whole table. Otherwise, filter by that region.
if selected_region == "All":
    filtered_df = df
else:
    filtered_df = df[df["REGION"] == selected_region]

# st.dataframe displays the table interactively (sortable, scrollable).
st.dataframe(filtered_df, use_container_width=True)

# 4. Graphs: Units Sold, Total Sales, Average Sales
st.header("Graphs")

# Group the filtered data by REGION and sum/average the metrics.
# This produces one row per region, perfect for a bar chart.
grouped = filtered_df.groupby("REGION").agg(
    units_sold=("SOLD UNITS", "sum"),       # total units sold per region
    total_sales=("TOTAL SALES", "sum"),     # total sales per region
    sales_average=("SALES AVERAGE", "mean") # average sales per region
)

# Units Sold chart
st.subheader("Units Sold by Region")
st.bar_chart(grouped["units_sold"])

# Total Sales chart
st.subheader("Total Sales by Region")
st.bar_chart(grouped["total_sales"])

# Average Sales chart
st.subheader("Average Sales by Region")
st.bar_chart(grouped["sales_average"])

# 5. Specific vendor details
st.header("Vendor details")

# Build a sorted list of all vendor names for the dropdown.
vendor_names = sorted(df["FULL NAME"].unique())

# Selectbox to pick a single vendor.
selected_vendor = st.selectbox("Choose a vendor:", vendor_names)

# Find the row in the DataFrame that matches the chosen vendor.
# .iloc[0] grabs the first matching row (there should only be one per name).
vendor_row = df[df["FULL NAME"] == selected_vendor].iloc[0]

# Show the vendor's information. st.write prints any value nicely.
st.write(f"**Name:** {vendor_row['FULL NAME']}")
st.write(f"**ID:** {vendor_row['ID']}")
st.write(f"**Region:** {vendor_row['REGION']}")
st.write(f"**Income:** ${vendor_row['INCOME']:,}")
st.write(f"**Units Sold:** {vendor_row['SOLD UNITS']:,}")
st.write(f"**Total Sales:** ${vendor_row['TOTAL SALES']:,}")
st.write(f"**Sales Average:** {vendor_row['SALES AVERAGE']:.4f}")
