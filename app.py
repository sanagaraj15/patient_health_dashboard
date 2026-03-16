import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(page_title="Patient Dashboard", layout="wide")
st.title("🏥 Patient Health Dashboard")
st.sidebar.header("Enter Patient Details")
name = st.sidebar.text_input("Patient Name")
age = st.sidebar.number_input("Age", min_value=1, max_value=120)
gender = st.sidebar.selectbox("Gender", ["Male", "Female", "Other"])
weight = st.sidebar.number_input("Weight (kg)", min_value=1.0)
height = st.sidebar.number_input("Height (cm)", min_value=1.0)
systolic = st.sidebar.number_input("Systolic BP")
diastolic = st.sidebar.number_input("Diastolic BP")
sugar = st.sidebar.number_input("Blood Sugar Level (mg/dL)")
if height > 0:
    bmi = weight / ((height/100) ** 2)
else:
    bmi = 0
if systolic < 120 and diastolic < 80:
    bp_status = "Normal"
elif systolic < 140 and diastolic < 90:
    bp_status = "Pre-Hypertension"
else:
    bp_status = "High BP"
if sugar < 140:
    sugar_status = "Normal"
elif sugar < 200:
    sugar_status = "Pre-Diabetes"
else:
    sugar_status = "Diabetes"
st.subheader("📋 Patient Summary")
col1, col2, col3 = st.columns(3)
col1.metric("BMI", round(bmi, 2))
col2.metric("Blood Pressure Status", bp_status)
col3.metric("Sugar Status", sugar_status)
data = {
    "Name": [name],
    "Age": [age],
    "Gender": [gender],
    "Weight": [weight],
    "Height": [height],
    "BMI": [round(bmi, 2)],
    "BP Status": [bp_status],
    "Sugar Status": [sugar_status]
}
df = pd.DataFrame(data)
st.subheader("📊 Patient Data Table")
st.dataframe(df)
st.subheader("📈 Health Chart")
fig, ax = plt.subplots()
ax.bar(["BMI", "Sugar"], [bmi, sugar])
st.pyplot(fig)
st.success("Dashboard Updated Successfully!")