from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import pandas as pd
import os

# Load ML model and label encoder
model = joblib.load("final_epds_rf_model.pkl")
label_encoder = joblib.load("final_label_encoder.pkl")

# Initialize Flask app
app = Flask(
    __name__,
    template_folder='templates',
    static_url_path='',
    static_folder='templates'
)

CORS(app)

# Serve the home page (index.html)
@app.route('/')
def home():
    return render_template("index.html")

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    answers = data.get("answers", [])

    # Ensure it's a DataFrame with the same column names used during training
    input_df = pd.DataFrame([answers], columns=[
        "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10"
    ])

    prediction = model.predict(input_df)[0]
    label = label_encoder.inverse_transform([prediction])[0]
    return jsonify({"risk": label})
# Run the Flask server
if __name__ == "__main__":
    app.run(debug=True)