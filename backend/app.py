import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

# =====================================================
# FIX PATH
# =====================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "model_artifacts", "model_pipeline.pkl")

model = joblib.load(MODEL_PATH)

# =====================================================
# HEALTH CHECK
# =====================================================
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Burnout Prediction API is running"})

# =====================================================
# PREDICT
# =====================================================
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        input_df = pd.DataFrame([data])

        prediction = model.predict(input_df)[0]

        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(input_df)[0]
            classes = model.classes_

            probability_dict = {
                classes[i]: float(proba[i])
                for i in range(len(classes))
            }
        else:
            probability_dict = {}

        return jsonify({
            "prediction": str(prediction),
            "probability": probability_dict
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)