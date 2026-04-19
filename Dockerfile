FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

# 🔥 retrain inside container
RUN python retrain.py

EXPOSE 5007

CMD ["python", "app.py"]