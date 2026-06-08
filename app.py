from flask import Flask, render_template, request

from utils.summarizer import generate_summary
from utils.classifier import classify_text
from utils.fuzzy_score import get_fuzzy_score

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""
    category = ""
    score = 0

    if request.method == "POST":

        text = request.form["text"]

        summary = generate_summary(text)

        category = classify_text(text)

        score = get_fuzzy_score(text, summary)

    return render_template(
        "index.html",
        summary=summary,
        category=category,
        score=score
    )

if __name__ == "__main__":
    app.run(debug=True)