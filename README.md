
# Loan Approval Prediction

## Project Overview
This project uses Machine Learning to predict whether a loan application will be approved or rejected based on applicant details.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models
- Logistic Regression
- Random Forest Classifier

## Model Performance

| Model | Accuracy |
|---|---:|
| Logistic Regression | 86.18% |
| Random Forest | 82.11% |

Logistic Regression was selected as the final model.

## Features
- Applicant information input
- Data preprocessing
- Loan approval prediction
- Interactive Streamlit interface

## How to Run

1. Install the required libraries:

   pip install streamlit pandas scikit-learn joblib

2. Run the application:

   streamlit run app.py

## Project Structure

- app.py: Streamlit application
- loan_model.pkl: Trained Logistic Regression model
- loan_preprocessor.pkl: Preprocessing pipeline
- random_forest_model.pkl: Trained Random Forest model

## Note
This is an educational machine learning project. Predictions are not actual bank loan decisions.
