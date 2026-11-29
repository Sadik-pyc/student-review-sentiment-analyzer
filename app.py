"""Web version of the Student Review Sentiment Analyzer.

The same rule-based analyser from sentiment_analyzer.py, with a web
page in front of it. Run it with:

    pip install -r requirements.txt
    python3 app.py

Then open http://127.0.0.1:5000 in a browser.
"""
import os

from flask import Flask, render_template, request

from sentiment_analyzer import analyse, analyse_file

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        review = request.form.get("review", "").strip()
        if review:
            result = analyse(review)
    return render_template("index.html", result=result)


@app.route("/batch")
def batch():
    results, summary = analyse_file(
        os.path.join(BASE, "reviews.csv"),
        os.path.join(BASE, "results.csv"),
    )
    return render_template("index.html", result=None,
                           results=results, summary=summary)


if __name__ == "__main__":
    # Render sets PORT; locally it defaults to 5000.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
