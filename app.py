# app.py
from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import os

# Create Flask app
app = Flask(__name__)

# === LOAD MODEL ===
MODEL_PATH = 'xgb_cipro_model.pkl'
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

model = joblib.load(MODEL_PATH)
print("Model loaded:", MODEL_PATH)

# === FEATURES ===
features = [
    'AGE', 'Gender', 'ESBL',
    'Ampicillin', 'Cefalotin', 'Ceftazidime',
    'Gentamicin', 'Fosfomycin', 'Nalidixic acid', 'Amikacin'
]

# === HOME PAGE ===
@app.route('/')
def home():
    return render_template('predict.html')

# === PREDICTION API ===
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        print("Received data:", data)  # Debug

        # Validate all features
        missing = [f for f in features if f not in data]
        if missing:
            return jsonify({"error": f"Missing: {missing}"}), 400

        # Create DataFrame
        df = pd.DataFrame([data])

        # Encode
        df['Gender'] = df['Gender'].map({'M': 1, 'F': 0})
        df['ESBL'] = 1 if str(data['ESBL']).upper() in ['YES', 'Y', '1'] else 0
        for col in features[3:]:
            df[col] = 1 if data[col] == 'R' else 0

        # Predict
        X = df[features]
        prob = float(model.predict_proba(X)[0][1])
        pred = 'Resistant' if prob >= 0.5 else 'Susceptible'

        # Top feature (simple logic)
        top_feature = next((c for c in features[3:] if data[c] == 'R'), "None")

        return jsonify({
            'prediction': pred,
            'probability': round(prob, 3),
            'top_feature': top_feature
        })

    except Exception as e:
        print("Error:", e)
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# === RUN LOCALLY (NO waitress, NO gunicorn) ===
if __name__ == '__main__':
    print("Starting Flask server at http://127.0.0.1:5000")
    print("Press Ctrl+C to stop")
    app.run(host='0.0.0.0', port=5000, debug=True)