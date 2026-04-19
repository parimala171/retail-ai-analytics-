# 🛒 Real-Time AI-Powered Retail Analytics Dashboard

## 📌 Project Overview

This project is an **end-to-end AI-powered retail analytics system** that integrates:

* Machine Learning models
* AI-based sentiment analysis
* Real-time API
* Interactive dashboard

It provides insights into **sales forecasting, customer churn, and sentiment trends**.

---

## 🚀 Features

* 📊 Sales Forecasting (Regression Model)
* 👥 Customer Churn Prediction (Classification Model)
* 💬 Sentiment Analysis (NLP)
* 🌐 Flask API for real-time predictions
* 📡 Simulated real-time data streaming
* 📈 Power BI dashboard visualization
* 🐳 Docker-based deployment

---

## 🧱 Project Architecture

```text
Data → ML Models → API → Streaming → Dashboard
```

---

## 📂 Project Structure

```text
RETAIL_AI_ANALYTICS/
│
├── data/                  # Dataset (excluded from repo)
├── models/                # Trained models
├── api/                   # Flask API
├── streaming/             # Real-time simulation
├── retrain.py             # ML training pipeline
├── app.py                 # API entry point
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 📥 Dataset

Datasets are not included due to size limitations.

You can use:

* Customer churn dataset
* Sales dataset
* Review dataset

Place them inside:

```text
data/
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## 🧠 Train Models

```bash
python retrain.py
```

---

## 🌐 Run API

```bash
python app.py
```

👉 Open:

```
http://127.0.0.1:5007
```

---

## 🐳 Run with Docker

```bash
docker build -t retail-ai-app .
docker run -p 5007:5007 retail-ai-app
```

---

## 📡 Sample API Request

```json
POST /predict_sales

{
  "Year": 2024,
  "Month": 5,
  "QUANTITYORDERED": 10,
  "PRICEEACH": 100
}
```

---

## 📊 Dashboard

Built using **Power BI** with:

* Sales trends
* Churn analysis
* Sentiment insights

---

## 🛠️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Flask
* NLP (TF-IDF)
* Power BI
* Docker

---

## 🔥 Key Highlights

* End-to-end ML pipeline
* Real-time API integration
* Scalable deployment using Docker
* Business-ready dashboard

---

## 🎯 Use Cases

* Retail analytics
* Customer retention strategies
* Sales optimization
* Customer feedback analysis

---

## 👨‍💻 Author

Parimala. S

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
