import streamlit as st
import pandas as pd

# -----------------------------
# Page Title
# -----------------------------
st.set_page_config(page_title="Predictive Forecasting Dashboard", layout="wide")

st.title("📊 Predictive Forecasting of Care Load & Placement Demand")

st.write("""
This dashboard provides insights into the HHS Unaccompanied Alien Children (UAC) Program.
It helps analyze historical trends and supports decision-making for government stakeholders.
""")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("HHS_Unaccompanied_Alien_Children_Program.csv")
st.dataframe(df.head())

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Convert numeric columns
numeric_columns = [
    "Children apprehended and placed in CBP custody*",
    "Children in CBP custody",
    "Children transferred out of CBP custody",
    "Children in HHS Care",
    "Children discharged from HHS Care"
]

for col in numeric_columns:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Dashboard Filter")

selected_column = st.sidebar.selectbox(
    "Select Data",
    numeric_columns
)

# -----------------------------
# Metrics
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Columns", len(df.columns))

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("Dataset Preview")
st.dataframe(df.head())

# -----------------------------
# Missing Values
# -----------------------------
st.subheader("Missing Values")
st.write(df.isnull().sum())

# -----------------------------
# Summary Statistics
# -----------------------------
st.subheader("Summary Statistics")
st.dataframe(df.describe())

# -----------------------------
# Interactive Line Chart
# -----------------------------
st.subheader(f"{selected_column} Over Time")

chart = (
    df[["Date", selected_column]]
    .dropna()
    .set_index("Date")
)

st.line_chart(chart)

# -----------------------------
# Bar Chart
# -----------------------------
st.subheader("Latest Values Comparison")

latest = df.sort_values("Date").dropna().iloc[-1]

bar_df = pd.DataFrame({
    "Category": [
        "CBP Apprehended",
        "CBP Custody",
        "Transferred",
        "HHS Care",
        "Discharged"
    ],
    "Value": [
        latest["Children apprehended and placed in CBP custody*"],
        latest["Children in CBP custody"],
        latest["Children transferred out of CBP custody"],
        latest["Children in HHS Care"],
        latest["Children discharged from HHS Care"]
    ]
})

st.dataframe(bar_df)
st.bar_chart(bar_df, x="Category", y="Value")

# -----------------------------
# Download Button
# -----------------------------
st.download_button(
    "📥 Download Dataset",
    df.to_csv(index=False),
    "HHS_Data.csv",
    "text/csv"
)

# -----------------------------
# Executive Summary
# -----------------------------
st.subheader("Executive Summary")

st.success("""
• The dashboard monitors historical trends in the UAC Program.

• It helps identify changes in care demand over time.

• Interactive visualizations support planning and resource allocation.

• Government stakeholders can use these insights for better operational decisions.
""")