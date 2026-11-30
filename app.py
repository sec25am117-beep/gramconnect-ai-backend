
from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)

# Load trained AI model
model = joblib.load("gramconnect_ai_model.pkl")

department_mapping = {
    "Road Damage": "Road Maintenance Department",
    "Streetlight": "Electricity Department",
    "Water Supply": "Water Supply Department",
    "Drainage": "Sanitation Department"
}

def predict_priority(complaint):
    text = complaint.lower()

    high = [
        "school", "accident", "danger",
        "overflow", "electric shock",
        "hospital", "major"
    ]

    medium = [
        "leaking", "blocked",
        "damaged", "not working", "broken"
    ]

    if any(word in text for word in high):
        return "High"

    if any(word in text for word in medium):
        return "Medium"

    return "Low"


@app.route("/", methods=["GET"])
def home():
    return "GramConnect AI API is running!"


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True) or {}
    complaint = data.get("complaint", "")

    if not isinstance(complaint, str) or not complaint.strip():
        return jsonify({
            "error": "Please enter a complaint"
        }), 400

    category = model.predict([complaint])[0]

    department = department_mapping.get(
        category,
        "Manual Review Required"
    )

    priority = predict_priority(complaint)

    return jsonify({
        "complaint": complaint,
        "category": category,
        "department": department,
        "priority": priority
    })


if __name__ == "__main__":
    app.run()
  
