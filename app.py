from flask import Flask, request, jsonify
import pandas as pd
import joblib

# Create Flask app
app = Flask(__name__)

# Load the trained model
model = joblib.load("model.pkl")

# Home route
@app.route("/")
def home():
    return "Heart Disease Prediction API is Running!"

# Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)

    return jsonify({
        "prediction": int(prediction[0])
    })

# Run the app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)