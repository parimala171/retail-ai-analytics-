import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
import os

# Create models folder if not exists
os.makedirs("models", exist_ok=True)

# ==============================
# CHURN MODEL (FINAL FIX 🔥)
# ==============================

df_churn = pd.read_csv("data/Customer-Churn.csv")

# Clean
df_churn.columns = df_churn.columns.str.strip()

# Remove heavy columns
df_churn = df_churn.drop(columns=[col for col in df_churn.columns if "customerID" in col])
df_churn = df_churn.drop(columns=[col for col in df_churn.columns if "TotalCharges" in col])

df_churn = df_churn.dropna()

# 🔥 IMPORTANT FIX
df_churn = pd.get_dummies(df_churn)
# FIND TARGET COLUMNS DYNAMICALLY
churn_cols = [col for col in df_churn.columns if "churn" in col.lower()]

print("Churn columns:", churn_cols)

# CASE 1: One-hot encoded
if len(churn_cols) > 1:
    target = [col for col in churn_cols if "yes" in col.lower()][0]
    X_churn = df_churn.drop(churn_cols, axis=1)

# CASE 2: Single column
else:
    target = churn_cols[0]
    X_churn = df_churn.drop(target, axis=1)

y_churn = df_churn[target]

# Split
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X_churn, y_churn)

# Model
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save
import pickle
pickle.dump(model, open("models/churn_model.pkl", "wb"))

print("Churn model trained ✅")

# =========================
# 2. SALES MODEL
# =========================

df_sales = pd.read_csv("data/sales_data.csv", encoding='latin-1')

df_sales['ORDERDATE'] = pd.to_datetime(df_sales['ORDERDATE'])

df_sales['Year'] = df_sales['ORDERDATE'].dt.year
df_sales['Month'] = df_sales['ORDERDATE'].dt.month

X_sales = df_sales[['Year','Month','QUANTITYORDERED','PRICEEACH']]
y_sales = df_sales['SALES']

sales_model = RandomForestRegressor()
sales_model.fit(X_sales, y_sales)

pickle.dump(sales_model, open("models/sales_model.pkl", "wb"))

print("Sales model trained ✅")


# =========================
# 3. SENTIMENT MODEL
# =========================

df_reviews = pd.read_csv("data/Reviews.csv")

# IMPORTANT: adjust text column
text_col = [col for col in df_reviews.columns if "text" in col.lower() or "review" in col.lower()][0]

df_reviews = df_reviews.dropna(subset=[text_col])

vectorizer = TfidfVectorizer(max_features=5000)
vectorizer.fit(df_reviews[text_col])

pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))

print("Sentiment model ready ✅")