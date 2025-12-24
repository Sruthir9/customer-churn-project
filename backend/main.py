from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import joblib
from preprocessor import preprocess_input
from database import get_connection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("../model/churn_model1.pkl")

@app.post("/predict")
def predict(data: dict,customer_id: str = Query(...)):

    processed_df = preprocess_input(data)

    prob = model.predict(processed_df)[0]
    pred = float(model.predict_proba(processed_df)[0][1])

    print(processed_df)
    print(model.predict_proba(processed_df))

    if prob=='Yes':
        prob=1
    elif prob=='No':
        prob=0

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                INSERT INTO churn_prediction (customer_id, churn_result, probability)
                VALUES (%s, %s, %s)
                """, (customer_id, prob, pred))

    conn.commit()
    cur.close()
    conn.close()

    return {
        "customer": customer_id,
        "churn_prediction": prob,
        "churn_probability": round(pred, 3)
    }

@app.get("/churn_history")
def get_churn_history():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT customer_id, churn_result, probability, created_at
        FROM churn_prediction
        ORDER BY created_at DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    history = []
    for row in rows:
        history.append({
            "customer_id": row[0],
            "churn_result": "Yes" if row[1] == 1 else "No",
            "churn_probability": row[2],
            "created_at": row[3]
        })
    return history
