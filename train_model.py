import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
import pickle

# Load dataset
data = pd.read_csv("laptop_dataset.csv",on_bad_lines='skip')

# Keep only required features
X = data[["Brand", "Processor", "RAM", "Storage"]]
y = data["Price"]

# Preprocessing for categorical and numerical columns
categorical_cols = ["Brand", "Processor"]
numeric_cols = ["RAM", "Storage"]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
    ("num", "passthrough", numeric_cols)
])

# Model pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", Ridge())
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Fit model
model.fit(X_train, y_train)

# Save model
with open("laptop_price_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as laptop_price_model.pkl")
