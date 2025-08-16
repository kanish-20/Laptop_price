# Laptop Price Prediction
## Overview

This project predicts the price of a laptop based on its specifications such as Brand, Processor, RAM, and Storage.
It uses **Ridge Regression**, a regularized version of Linear Regression, to provide stable and accurate predictions while avoiding overfitting.

## Features Used

- Brand (e.g., Dell, HP, Lenovo, Apple, etc.)

- Processor (e.g., i3, i5, i7, M1, Ryzen 5, Ryzen 7)

- RAM (in GB)

- Storage (in GB)

 # Project Structure
 ```
Laptop_price/
│
├── app.py                  # Flask web application
├── train_model.py          # Script to train and save the Ridge Regression model
├── laptop_price_model.pkl  # Saved model file
├── templates/
│   └── index.html          # HTML form for input
├── static/
│   └── style.css           # CSS for styling
├── dataset.csv             # Sample dataset
└── README.md               # Project documentation
```

## How to Run
### Install Dependencies
```
pip install flask scikit-learn pandas
```

### Train the Model
```
python train_model.py
```

### Run the web app
```
python app.py
```

### Open the browser
```
http://127.0.0.1:5000/
```

## Screenshots

![WhatsApp Image 2025-08-16 at 22 51 07](https://github.com/user-attachments/assets/7c0e2fe0-550c-4087-b05d-d9f610fa3512)

![WhatsApp Image 2025-08-16 at 22 51 07 (1)](https://github.com/user-attachments/assets/b1988593-f1e6-4dd7-be58-79477ae6ebfc)

