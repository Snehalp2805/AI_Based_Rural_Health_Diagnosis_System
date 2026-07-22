from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)
CORS(app)   # 🔥 IMPORTANT (fixes connection issue)

# Load dataset
data = pd.read_csv("dataset.csv")

# Features
X = data.drop(["disease", "risk", "description", "precaution"], axis=1)

# Target
y = data["disease"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

@app.route("/predict", methods=["POST"])
def predict():
    symptoms = request.form

    input_data = []
    for col in X.columns:
        input_data.append(1 if col in symptoms else 0)

    prediction = model.predict([input_data])[0]

    row = data[data["disease"] == prediction].iloc[0]

    return jsonify({
        "disease": prediction,
        "risk": row["risk"],
        "description": row["description"],
        "precaution": row["precaution"]
    })

if __name__ == "__main__":
    app.run(debug=True)