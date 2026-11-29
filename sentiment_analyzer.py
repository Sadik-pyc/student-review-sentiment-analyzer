"""
Student Review Sentiment Analyzer Using Rules
------------------------------------------------
Mini Project - Artificial Intelligence
Team No. 5, CSE Section C, BBIT, Academic Year 2026-2027

Team members:
  27600124148  ABDUS SAMAD SK
  27600124149  SK MD NUR ALAM
  27600124150  SK SADIK MOHAMMAD
  27600124151  TOUFIQ ALAM
  27600124152  SUMAN PAL

Method: rule-based NLP (lexicon + negation + intensifier).
No machine-learning training, no internet, no external library.
Only the Python standard library is used.

How to run:
  python3 sentiment_analyzer.py
      -> analyses every review in reviews.csv, prints the
         result of each review and a summary, and writes
         results.csv in the same folder.

  python3 sentiment_analyzer.py "The teaching is very good"
      -> analyses the single review given on the command line.

  python3 sentiment_analyzer.py --test
      -> runs the 12 fixed test cases used in Chapter 6 of
         the project report.
"""

import csv
import re
import sys
from collections import Counter

# ------------------------------------------------------------------
# 1. Word lists (lexicon). A word is +1 if it is in POSITIVE,
#    -1 if it is in NEGATIVE, 0 otherwise. The lists were made
#    from the words students actually use in college reviews.
# ------------------------------------------------------------------

POSITIVE = {
    "good", "great", "excellent", "best", "nice", "helpful", "friendly",
    "supportive", "clear", "easy", "interesting", "enjoyable", "amazing",
    "wonderful", "fantastic", "brilliant", "superb", "outstanding",
    "impressive", "useful", "practical", "well", "clean", "neat",
    "organised", "organized", "punctual", "patient", "kind", "polite",
    "motivating", "inspiring", "knowledgeable", "experienced", "skilled",
    "fair", "honest", "happy", "satisfied", "pleased", "love", "loved",
    "like", "liked", "enjoy", "enjoyed", "recommend", "recommended",
    "comfortable", "peaceful", "quiet", "fast", "quick", "smooth",
    "affordable", "cheap", "tasty", "fresh", "modern", "updated",
    "regular", "sincere", "dedicated", "hardworking", "smart",
}

NEGATIVE = {
    "bad", "worst", "poor", "terrible", "awful", "horrible", "useless",
    "boring", "difficult", "hard", "confusing", "unclear", "slow",
    "late", "rude", "strict", "unfair", "biased", "careless", "lazy",
    "dirty", "unclean", "crowded", "noisy", "expensive", "costly",
    "stale", "cold", "broken", "old", "outdated", "irregular",
    "absent", "missing", "weak", "worried", "angry", "frustrated",
    "disappointed", "unhappy", "dissatisfied", "hate", "hated",
    "dislike", "disliked", "complain", "complaint", "problem",
    "problems", "issue", "issues", "delay", "delayed", "cancelled",
    "canceled", "waste", "wasted", "tough", "stressful", "tiring",
}

# Words that make the next sentiment word stronger.
INTENSIFIERS = {
    "very": 2, "really": 2, "extremely": 3, "highly": 2, "so": 2,
    "too": 2, "quite": 2, "much": 2, "super": 2, "absolutely": 3,
    "totally": 2, "completely": 2,
}

# Words that reverse the sentiment of the words after them.
NEGATIONS = {"not", "no", "never", "none", "nobody", "nothing",
             "neither", "nor", "cannot", "cant", "don't", "doesnt",
             "didnt", "isnt", "wasnt", "wont", "shouldnt"}

# Aspect keywords: which part of college the review talks about.
ASPECTS = {
    "Teaching": {"teacher", "teachers", "teaching", "faculty", "professor", "sir",
                 "mam", "ma'am", "lecture", "lectures", "class",
                 "classes", "subject", "syllabus", "notes", "doubt",
                 "doubts", "explains", "explain", "concept"},
    "Lab": {"lab", "labs", "practical", "practicals", "experiment",
            "computer", "computers", "system", "systems", "equipment"},
    "Library": {"library", "books", "book", "reading", "study"},
    "Canteen": {"canteen", "food", "lunch", "snacks", "meal", "meals"},
    "Placement": {"placement", "placements", "job", "jobs", "company",
                  "companies", "interview", "training"},
    "Campus": {"campus", "hostel", "bus", "transport", "parking",
               "ground", "wifi", "internet", "washroom", "toilet"},
}


def tokenize(text):
    """Lower-case the text and split it into words."""
    text = text.lower()
    text = text.replace("'", "")
    return re.findall(r"[a-z]+", text)


def find_aspects(tokens):
    """Return the list of aspects mentioned in the review."""
    found = []
    for aspect, keywords in ASPECTS.items():
        if any(word in keywords for word in tokens):
            found.append(aspect)
    return found


def analyse(text):
    """Analyse one review.

    Returns a dictionary with the review, its score, its label
    (Positive / Negative / Neutral), the words that decided it,
    and the aspects it mentions.
    """
    tokens = tokenize(text)
    score = 0
    matched = []

    for i, word in enumerate(tokens):
        if word not in POSITIVE and word not in NEGATIVE:
            continue

        # Base value of this word: +1 or -1.
        value = 1 if word in POSITIVE else -1

        # Intensifier just before the word, e.g. "very good".
        if i > 0 and tokens[i - 1] in INTENSIFIERS:
            value = value * INTENSIFIERS[tokens[i - 1]]

        # Negation in the three words before it, e.g. "not good",
        # "never helpful". The negation flips the sign.
        window = tokens[max(0, i - 3):i]
        if any(w in NEGATIONS for w in window):
            value = -value

        score += value
        matched.append(word)

    if score > 0:
        label = "Positive"
    elif score < 0:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "review": text,
        "tokens": tokens,
        "score": score,
        "label": label,
        "matched_words": matched,
        "aspects": find_aspects(tokens),
    }


def analyse_file(input_csv, output_csv):
    """Analyse every review in a CSV file (columns: id, review,
    expected). Returns (results list, summary dictionary)."""
    results = []
    with open(input_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            result = analyse(row["review"])
            result["id"] = row["id"]
            result["expected"] = row["expected"]
            result["correct"] = result["label"] == row["expected"]
            results.append(result)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "review", "score", "predicted",
                         "expected", "correct", "aspects"])
        for r in results:
            writer.writerow([r["id"], r["review"], r["score"],
                             r["label"], r["expected"],
                             "Yes" if r["correct"] else "No",
                             "; ".join(r["aspects"]) or "-"])

    total = len(results)
    correct = sum(1 for r in results if r["correct"])
    counts = Counter(r["label"] for r in results)
    summary = {
        "total": total,
        "correct": correct,
        "accuracy": round(100.0 * correct / total, 1) if total else 0.0,
        "positive": counts.get("Positive", 0),
        "negative": counts.get("Negative", 0),
        "neutral": counts.get("Neutral", 0),
    }
    return results, summary


# The 12 fixed test cases used in Chapter 6 of the report.
TEST_CASES = [
    ("The teaching is very good.", "Positive"),
    ("The lab is very bad and the computers are broken.", "Negative"),
    ("The library is open from 9 to 5.", "Neutral"),
    ("The teacher is not good.", "Negative"),
    ("The canteen food is not bad.", "Positive"),
    ("", "Neutral"),
    ("Good", "Positive"),
    ("The faculty is extremely helpful and supportive.", "Positive"),
    ("The placement training is useless and boring.", "Negative"),
    ("The classes are good but the lab is bad.", "Neutral"),
    ("I love this college.", "Positive"),
    ("!!! ???", "Neutral"),
]


def run_tests():
    print("TEST CASES (Chapter 6)")
    print("-" * 70)
    passed = 0
    for i, (text, expected) in enumerate(TEST_CASES, 1):
        result = analyse(text)
        ok = result["label"] == expected
        passed += 1 if ok else 0
        print(f"TC-{i:02d}  Expected: {expected:<9} Got: {result['label']:<9}"
              f" Score: {result['score']:>3}  {'PASS' if ok else 'FAIL'}"
              f"   | {text!r}")
    print("-" * 70)
    print(f"Passed: {passed} / {len(TEST_CASES)}")
    return passed


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
        return

    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        result = analyse(text)
        print("Review :", result["review"])
        print("Score  :", result["score"])
        print("Result :", result["label"])
        print("Words  :", ", ".join(result["matched_words"]) or "none")
        print("Aspects:", ", ".join(result["aspects"]) or "none")
        return

    results, summary = analyse_file("reviews.csv", "results.csv")
    print("STUDENT REVIEW SENTIMENT ANALYZER  (rule-based)")
    print("=" * 70)
    for r in results:
        mark = "OK " if r["correct"] else "MISS"
        print(f"[{mark}] {r['id']:>3}  Score {r['score']:>3}  "
              f"{r['label']:<9} (expected {r['expected']:<9})  "
              f"{r['review']}")
    print("=" * 70)
    print(f"Total reviews : {summary['total']}")
    print(f"Positive      : {summary['positive']}")
    print(f"Negative      : {summary['negative']}")
    print(f"Neutral       : {summary['neutral']}")
    print(f"Correct       : {summary['correct']} / {summary['total']}")
    print(f"Accuracy      : {summary['accuracy']}%")
    print("Results saved to results.csv")


if __name__ == "__main__":
    main()
