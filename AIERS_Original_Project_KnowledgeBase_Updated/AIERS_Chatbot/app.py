from flask import Flask, render_template, request, jsonify
from pathlib import Path
import re
import sqlite3

app = Flask(__name__)
DB_PATH = Path(__file__).parent / "college.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def ensure_database():
    """Create the knowledge-base table when the project is first started."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS information (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                question TEXT NOT NULL UNIQUE,
                answer TEXT NOT NULL,
                keywords TEXT
            )
        """)


def words(text):
    return re.findall(r"[a-z0-9]+", str(text).lower())


def get_answer(message):
    cleaned_words = words(message)
    cleaned = " ".join(cleaned_words)
    if not cleaned:
        return "Please type a question and I'll do my best to help."

    with get_connection() as connection:
        rows = connection.execute(
            "SELECT category, question, answer, keywords FROM information"
        ).fetchall()

    best_answer = None
    best_score = 0
    for row in rows:
        score = 0
        question_words = words(row["question"] or "")
        keyword_list = [part.strip() for part in (row["keywords"] or "").split(",") if part.strip()]

        for keyword in keyword_list:
            kw_words = words(keyword)
            kw = " ".join(kw_words)
            if kw and kw in cleaned:
                score += len(kw_words) + 2
            else:
                score += sum(1 for word in kw_words if word in cleaned_words)

        score += sum(1 for word in set(question_words) if len(word) > 2 and word in cleaned_words)

        if score > best_score:
            best_score = score
            best_answer = row["answer"]

    if best_answer and best_score > 0:
        return best_answer

    return (
        "I couldn't match that question to my current college information. "
        "Try asking about admissions, eligibility, fees, scholarships, courses, "
        "hostel, transport, facilities or placements."
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    if not message:
        return jsonify({"reply": "Please enter a message."}), 400
    return jsonify({"reply": get_answer(message)})


ensure_database()

if __name__ == "__main__":
    app.run(debug=True)
