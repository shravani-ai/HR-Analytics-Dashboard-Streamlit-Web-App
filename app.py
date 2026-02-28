import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="HR Dashboard", layout="wide")
st.title("👩‍💼 HR Analytics Dashboard")

# ----------------------------
# File Upload Option
# ----------------------------
uploaded_file = st.sidebar.file_uploader(
    "Upload HR CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")
else:
    st.warning("⚠ Please upload a CSV file")
    st.stop()

# -----------------------------
# 1️⃣ Line Graph (Average Salary by Age)
# -----------------------------
st.subheader("1️⃣ Line Graph - Average Salary by Age")

avg_salary_by_age = df.groupby("Age")["MonthlyIncome"].mean()

plt.figure()
plt.plot(avg_salary_by_age.index, avg_salary_by_age.values, label="Avg Salary")
plt.title("Average Salary by Age")
plt.xlabel("Age")
plt.ylabel("Average Monthly Income")
plt.legend()
st.pyplot(plt)

# -----------------------------
# 2️⃣ Bar Chart (Attrition Count)
# -----------------------------
st.subheader("2️⃣ Bar Chart - Attrition Count")

attrition_count = df["Attrition"].value_counts()

plt.figure()
plt.bar(attrition_count.index, attrition_count.values)
plt.title("Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
st.pyplot(plt)

# -----------------------------
# 3️⃣ Scatter Plot (Age vs Salary)
# -----------------------------
st.subheader("3️⃣ Scatter Plot - Age vs Salary")

plt.figure()
plt.scatter(df["Age"], df["MonthlyIncome"], label="Employees")
plt.title("Age vs Monthly Income")
plt.xlabel("Age")
plt.ylabel("Monthly Income")
plt.legend()
st.pyplot(plt)

# -----------------------------
# 4️⃣ Histogram (Age Distribution)
# -----------------------------
st.subheader("4️⃣ Histogram - Age Distribution")

plt.figure()
plt.hist(df["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
st.pyplot(plt)

# -----------------------------
# 5️⃣ Pie Chart (Department Distribution)
# -----------------------------
st.subheader("5️⃣ Pie Chart - Department Distribution")

dept_count = df["Department"].value_counts()

plt.figure()
plt.pie(dept_count.values, labels=dept_count.index, autopct="%1.1f%%")
plt.title("Department Distribution")
st.pyplot(plt)

# -----------------------------
# Raw Data Preview
# -----------------------------
st.subheader("📄 Data Preview")
st.dataframe(df.head())