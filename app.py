
import streamlit as st
import pandas as pd
import joblib

# Load model and preprocessor
model = joblib.load("loan_model.pkl")
preprocessor = joblib.load("loan_preprocessor.pkl")

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Loan Approval Prediction")
st.write("Enter applicant details to predict loan approval.")

st.subheader("Applicant Information")

with st.form("loan_form"):

    gender = st.selectbox("Gender", ["Male", "Female"])
    married = st.selectbox("Married", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["Yes", "No"])

    applicant_income = st.number_input(
        "Applicant Income", min_value=0, value=5000
    )

    coapplicant_income = st.number_input(
        "Coapplicant Income", min_value=0, value=2000
    )

    loan_amount = st.number_input(
        "Loan Amount", min_value=1, value=150
    )

    loan_term = st.selectbox(
        "Loan Amount Term (Months)", [360, 180, 120, 60, 36, 12]
    )

    credit_history = st.selectbox(
        "Credit History", [1.0, 0.0]
    )

    property_area = st.selectbox(
        "Property Area", ["Urban", "Semiurban", "Rural"]
    )

    submit = st.form_submit_button("Predict Loan Status")

if submit:

    applicant_data = {
        "Gender": gender,
        "Married": married,
        "Dependents": dependents,
        "Education": education,
        "Self_Employed": self_employed,
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Property_Area": property_area
    }

    applicant_df = pd.DataFrame([applicant_data])

    processed_data = preprocessor.transform(applicant_df)

    prediction = model.predict(processed_data)

    st.subheader("Prediction Result")

    if prediction[0] == "Y":
        st.success("Congratulations! Loan Approved.")
    else:
        st.error("Sorry! Loan Rejected.")
