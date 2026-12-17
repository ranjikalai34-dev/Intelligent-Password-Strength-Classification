from flask import Flask, render_template, request, jsonify
from model import train_models, extract_features

app = Flask(__name__)
models = train_models()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str) or not password:
        return jsonify({"error": "Please enter a password."}), 400

    features = extract_features(password)
    results = {}
    for name, model in models.items():
        results[name] = model.predict([features])[0]

    # The password is used only for this request. It is not saved or logged.
    return jsonify({
        "random_forest": results["Random Forest"],
        "logistic_regression": results["Logistic Regression"]
    })

if __name__ == "__main__":
    app.run(debug=True)
