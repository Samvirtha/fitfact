from flask import Flask, render_template, request
from model_integration import classify_claim

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        claim = request.form["claim"]
        verdict, confidence = classify_claim(claim)
        result = f"Verdict: {verdict} (Confidence: {confidence})"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
