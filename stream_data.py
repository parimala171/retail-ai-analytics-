import requests
import time

while True:
    data = {
        "Year": 2024,
        "Month": 5,
        "QUANTITYORDERED": 10,
        "PRICEEACH": 100
    }

    try:
        res = requests.post("http://127.0.0.1:5007/predict_sales", json=data)
        print(res.json())
    except:
        print("API not running")

    time.sleep(2)