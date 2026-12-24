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

Logistic Regression was selected as the final model based on its overall evaluation performance.

## Features
- Applicant information input
- Data preprocessing
- Loan approval prediction
- Interactive Streamlit interface

## How to Run

Install the required libraries:

```bash
pip install streamlit pandas scikit-learn joblib
```

Run the application:

```bash
streamlit run app.py
```

## Project Structure

```text
Loan-Approval-Prediction/
├── app.py
├── README.md
├── loan_model.pkl
├── loan_preprocessor.pkl
└── random_forest_model.pkl
```

## Note
This is an educational machine learning project. Predictions are not actual bank loan decisions.
