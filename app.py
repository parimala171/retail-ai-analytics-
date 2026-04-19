from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

churn_model = pickle.load(open("models/churn_model.pkl","rb"))
sales_model = pickle.load(open("models/sales_model.pkl","rb"))

@app.route("/")
def home():
    return "Retail AI API Running"

# Churn Prediction
@app.route("/predict_churn", methods=["POST"])
def churn():
    data = request.get_json()
    features = np.array(list(data.values())).reshape(1,-1)
    pred = churn_model.predict(features)[0]
    return jsonify({"Churn": int(pred)})

# Sales Prediction
@app.route("/predict_sales", methods=["POST"])
def sales():
    data = request.get_json()
    features = np.array(list(data.values())).reshape(1,-1)
    pred = sales_model.predict(features)[0]
    return jsonify({"Sales": float(pred)})

if __name__ == "__main__":
    app.run(port=5007)