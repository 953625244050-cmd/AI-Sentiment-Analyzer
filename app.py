
from flask import Flask, render_template, request, jsonify
import joblib
import os

app = Flask(__name__)

# Load trained AI model
model_path = os.path.join(
    os.path.dirname(__file__), "model.pkl"
)

model = joblib.load(model_path)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    try:
        data = request.get_json(silent=True) or {}

        text = data.get("text", "").strip()

        if not text:
            return jsonify({
                "error": "Please enter a sentence."
            }), 400

        if len(text) > 1000:
            return jsonify({
                "error": "Please enter less than 1000 characters."
            }), 400

        # Predict sentiment
        prediction = model.predict([text])[0]

        return jsonify({
            "mood": prediction
        })

    except Exception:
        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
