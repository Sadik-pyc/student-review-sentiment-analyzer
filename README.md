# Student Review Sentiment Analyzer Using Rules

Mini Project — Artificial Intelligence, Team No. 5, CSE Section C,
Budge Budge Institute of Technology (BBIT), Academic Year 2026-2027.

A rule-based sentiment analyzer for student reviews. It reads one review,
or a file of reviews, and labels each one Positive, Negative or Neutral,
with a score and the aspect it talks about (Teaching, Lab, Library,
Canteen, Placement or Campus). No machine learning, no trained model —
every result can be traced back to the words in the review.

Team: Abdus Samad Sk (27600124148), Sk Md Nur Alam (27600124149),
Sk Sadik Mohammad (27600124150), Toufiq Alam (27600124151),
Suman Pal (27600124152).

## How it works

1. The review is split into words (lower case, punctuation removed).
2. Each word is looked up in two lists: 65 positive words, 60 negative words.
3. A positive word scores +1, a negative word scores -1.
4. An intensifier just before the word multiplies the score
   (`very` = x2, `extremely` = x3).
5. A negation in the three words before the word flips the sign
   (`not good` scores -1, `not bad` scores +1).
6. Total score above zero is Positive, below zero is Negative,
   zero is Neutral.

Example: "The teachers are very helpful and the lab is excellent."
`helpful` (+1, with `very` before it, so +2) and `excellent` (+1)
give a score of +3, so the label is Positive.

## Run

Python 3.10 or above. The command-line program needs no extra
libraries — Python standard library only, so there is nothing to
install for it.

```bash
# One review
python3 sentiment_analyzer.py "The teaching is very good"

# All 30 reviews in reviews.csv (writes results.csv)
python3 sentiment_analyzer.py

# The 12 fixed test cases
python3 sentiment_analyzer.py --test
```

## Web version

The same analyser, with a web page in front of it. Write a review,
click Analyse, and see the label, score, matched words and aspects.
The batch page analyses all 30 test reviews.

```bash
pip install -r requirements.txt
python3 app.py
```

Then open http://127.0.0.1:5000 in a browser.

## Deploy on Render (free)

The code lives on GitHub. Render reads it from there and hosts the
web version.

1. Push this folder to GitHub (repo: Sadik-pyc/student-review-sentiment-analyzer).
2. On render.com, click **New +** and choose **Web Service**.
3. Pick the GitHub repo. Render reads `render.yaml` and fills in the
   settings itself: Python, free plan, `pip install -r requirements.txt`,
   start command `gunicorn app:app`.
4. Click **Deploy**. The live link will look like
   https://student-review-sentiment-analyzer.onrender.com

Note: on the free plan the site sleeps after about 15 minutes with no
visitors, so the first visit after a while takes about a minute to wake
up. After that it works normally.

## Results (real run, 29 Nov 2026)

- 30 reviews: 14 Positive, 13 Negative, 3 Neutral
- Correct: 30 / 30 (100.0% on this small, team-written set)
- Test cases: 12 / 12 passed

The 30 reviews were written by the team using words that are in the
word lists, and the set is small. On real student reviews, with sarcasm,
slang, spelling mistakes and mixed feelings, the accuracy will be lower.
See Chapter 6 and 7 of the project report for the full testing summary
and the limitations.

## Files

- `sentiment_analyzer.py` — the program (command-line version)
- `app.py` — the web version (Flask, uses the same `analyse()` function)
- `templates/index.html` — the web page: review box, Analyse button, result card, batch table
- `Procfile` — tells Render how to start the web version (`gunicorn app:app`)
- `render.yaml` — Render settings: Python, free plan, build and start commands
- `reviews.csv` — 30 test reviews with expected labels
- `results.csv` — output written by the program (created on the first run)
- `requirements.txt` — Flask 3.1.3 and Gunicorn 23.0.0, for the web version only
- `.gitignore` — keeps generated files out of the repository
