import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide")
st.title("👩‍💼 HR Attrition Dashboard")

# ----------------------------
# File Upload Section
# ----------------------------
st.sidebar.header("📂 Upload HR CSV File")

uploaded_file = st.sidebar.file_uploader(
    "Upload your HR dataset (CSV)",
    type=["csv"]
)

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

# If file uploaded
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.success("✅ File uploaded successfully!")

# If no file uploaded
else:
    st.warning("⚠ Please upload HR CSV file from sidebar")
    st.stop()   # Stop app until file is uploaded

# ----------------------------
# KPI Section
# ----------------------------
total_emp = df.shape[0]

# Safe attrition calculation
if "Yes" in df["Attrition"].values:
    attrition_rate = (df["Attrition"].value_counts(normalize=True)["Yes"]) * 100
else:
    attrition_rate = 0

avg_salary = df["MonthlyIncome"].mean()

c1, c2, c3 = st.columns(3)
c1.metric("👥 Total Employees", total_emp)
c2.metric("🚪 Attrition Rate", f"{attrition_rate:.2f}%")
c3.metric("💰 Avg Salary", f"${avg_salary:,.0f}")

st.markdown("---")

# ----------------------------
# Charts
# ----------------------------

# Attrition by Department
dept = df.groupby("Department")["Attrition"].value_counts().unstack()
fig1 = px.bar(dept, barmode="group", title="Attrition by Department")
st.plotly_chart(fig1, use_container_width=True)

# Age Distribution
fig2 = px.histogram(df, x="Age", color="Attrition",
                    title="Age Distribution by Attrition")
st.plotly_chart(fig2, use_container_width=True)

# Salary vs Attrition
fig3 = px.box(df, x="Attrition", y="MonthlyIncome",
              title="Salary Comparison")
st.plotly_chart(fig3, use_container_width=True)

# ----------------------------
# Raw Data Preview
# ----------------------------
st.subheader("📄 Data Preview")
st.dataframe(df.head())