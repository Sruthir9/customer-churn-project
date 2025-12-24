from unittest.mock import inplace

import pandas as pd
import joblib

scaler = joblib.load("../model/scaler.pkl")
feature_columns = joblib.load("../model/feature_columns.pkl")

binary_cols = [
    'Dependents','Senior Citizen','Partner','Phone Service',
    'Multiple Lines','Online Security','Online Backup',
    'Device Protection','Tech Support','Streaming TV',
    'Streaming Movies','Paperless Billing'
]

def preprocess_input(input_data: dict):

    df = pd.DataFrame([input_data])

    df.replace({
        'No phone service': 'No',
        'No internet service': 'No'
    },inplace=True)

    df.rename(columns={
        'SeniorCitizen': 'Senior Citizen',
        'PhoneService': 'Phone Service',
        'MonthlyCharges': 'Monthly Charges',
        'TotalCharges': 'Total Charges'
    }, inplace=True)

    for col in binary_cols:
        df[col] = df[col].map({'Yes':1,'No':0})

    df['Gender'] = df['Gender'].map({'Male':1,'Female':0})

    num_cols = ['Monthly Charges','Total Charges']
    df[num_cols] = scaler.transform(df[num_cols])

    df = pd.get_dummies(df, columns=[
        'Contract','Payment Method','Internet Service'
    ], drop_first=True)

    df = df.reindex(columns=feature_columns, fill_value=0)

    df.astype(float)

    return df
