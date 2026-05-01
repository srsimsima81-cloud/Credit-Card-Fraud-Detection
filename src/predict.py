import joblib
import numpy as np

model = joblib.load("models/fraud_model.pkl")
scaler = joblib.load("models/scaler.pkl")

def predict_fraud(data):

    arr = np.array(data).reshape(1, -1)
    arr = scaler.transform(arr)

    pred = model.predict(arr)[0]
    prob = model.predict_proba(arr)[0][1]

    return pred, round(prob * 100, 2)