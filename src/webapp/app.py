from flask import Flask, render_template, request
import joblib
import os

def create_app():
    app = Flask(__name__)

    model_path = os.path.join(os.path.dirname(__file__), "..", "models", "model.pkl")
    vect_path = os.path.join(os.path.dirname(__file__), "..", "models", "vectorizer.pkl")

    model = joblib.load(model_path)
    vectorizer = joblib.load(vect_path)

    @app.route("/", methods=["GET", "POST"])
    def index():
        result = None
        
        if request.method == "POST":
            email_text = request.form.get("email_text", "")
            X = vectorizer.transform([email_text])
            pred = model.predict(X)[0]
            prob = max(model.predict_proba(X)[0])

            result = {
                "label": "phishing" if pred == 1 else "legitimate",
                "probability": prob,
                "email_text": email_text
            }

        return render_template("index.html", result=result)

    return app
