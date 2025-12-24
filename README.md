An end-to-end machine learning web application that predicts the customer churn probability using a Logistic Regression Model, with a complete pipeline from form input, data preprocessing, model prediction and storage of results.
The system includes:
1. A trained ML pipeline
2. Backend API to store/display predictions
3. Angular UI for input and visualization
4. PostgreSQL database to store the results

Machine Learning:
Model:Logistic Regression
Preprocessing: StandardScaler and One-Hot Encoding
Output: Churn probability and Final prediction

API Endpoints:
1. POST (/predict):
   Accepts customer data and runs the preprocessing and model prediction. The results are stored and the probability and prediction are returned to the user.
2. GET (/history):
   Fetches all the data stored in the table for all the customers.

Frontend:
Angular form is used for the customer input.
The result is displayed.
The history of all predictions are also displayed in a table.

Database:
Table: churn_prediction
Columns:
1.customer_id
2.churn_result
3.prediction
4.created_at

Tech Stack:
Frontend: Angular
Backend: Python (FastAPI)
ML: ScikitLearn, Pandas
Database: PostgreSQL
