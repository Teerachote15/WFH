import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

# =====================================================
# LOAD MODEL
# =====================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "model_artifacts", "model_pipeline.pkl")
model = joblib.load(MODEL_PATH)

# =====================================================
# LOAD DATASET (1800 records)
# =====================================================
DATA_PATH = r"C:\Users\mossl\OneDrive\Desktop\Work\WFH\Raw Zone\work_from_home_burnout_dataset.csv"

df = pd.read_csv(DATA_PATH)

TARGET = "burnout_risk"

# นับจาก dataset จริง
dataset_counts = df[TARGET].value_counts()

dataset_low = int(dataset_counts.get("Low", 0))
dataset_medium = int(dataset_counts.get("Medium", 0))
dataset_high = int(dataset_counts.get("High", 0))
dataset_total = int(len(df))

print("✅ Dataset Loaded:", dataset_total)

# =====================================================
# LIVE PREDICTION LOG
# =====================================================
prediction_log = []

# =====================================================
# ROUTES
# =====================================================

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Burnout Prediction API is running"})

# ---------------- PREDICT ----------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        global prediction_log

        data = request.get_json()
        input_df = pd.DataFrame([data])

        prediction = model.predict(input_df)[0]
        prediction_log.append(str(prediction))

        probability_dict = {}
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(input_df)[0]
            classes = model.classes_
            probability_dict = {
                classes[i]: float(proba[i])
                for i in range(len(classes))
            }

        return jsonify({
            "prediction": str(prediction),
            "probability": probability_dict
        })

    except Exception as e:
        return jsonify({"error": str(e)})

# ---------------- LIVE STATS ----------------
@app.route("/stats", methods=["GET"])
def stats():
    return jsonify({
        "Low": prediction_log.count("Low"),
        "Medium": prediction_log.count("Medium"),
        "High": prediction_log.count("High"),
        "Total": len(prediction_log)
    })

# ---------------- DATASET STATS ----------------
@app.route("/dataset-stats", methods=["GET"])
def dataset_stats():
    return jsonify({
        "Low": dataset_low,
        "Medium": dataset_medium,
        "High": dataset_high,
        "Total": dataset_total
    })

# =====================================================
# RUN
# =====================================================
if __name__ == "__main__":
    app.run(debug=True)