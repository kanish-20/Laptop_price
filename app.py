from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model
model = pickle.load(open("laptop_price_model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        brand = request.form["brand"]
        processor = request.form["processor"]
        ram = int(request.form["ram"])
        storage = int(request.form["storage"])

        # Create dataframe for prediction
        input_data = pd.DataFrame([[brand, processor, ram, storage]],
                                  columns=["Brand", "Processor", "RAM", "Storage"])

        prediction = model.predict(input_data)[0]
        return render_template("index.html", prediction=round(prediction, 2))

    return render_template("index.html", prediction=None)

if __name__ == "__main__":
    app.run(debug=True)
