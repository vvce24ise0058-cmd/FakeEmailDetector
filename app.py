import re
import sqlite3
from datetime import datetime, timezone
from flask import Flask, render_template, request

app = Flask(__name__)
DB_PATH = "email_checks.db"

# Starter list for demonstration. Add or update domains as needed.
DISPOSABLE_DOMAINS = {
    "tempmail.com", "10minutemail.com", "guerrillamail.com",
    "mailinator.com", "yopmail.com", "throwawaymail.com",
    "temp-mail.org", "getnada.com"
}

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z]{2,})+$")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS checks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL,
                status TEXT NOT NULL,
                score INTEGER NOT NULL,
                reasons TEXT NOT NULL,
                checked_at TEXT NOT NULL
            )
        """)

def check_email(email):
    email = (email or "").strip()
    reasons = []
    score = 0

    if not email:
        return {"status": "Invalid", "score": 100, "reasons": ["Please enter an email address."]}

    if len(email) > 254 or not EMAIL_PATTERN.fullmatch(email):
        return {"status": "Invalid", "score": 100, "reasons": ["Email format is invalid."]}

    local, domain = email.rsplit("@", 1)
    domain = domain.lower()

    if domain in DISPOSABLE_DOMAINS:
        score += 90
        reasons.append("Domain is listed as a disposable email provider.")

    if len(local) >= 25:
        score += 10
        reasons.append("Unusually long email username.")

    if re.search(r"(.)\1{5,}", local):
        score += 15
        reasons.append("Repeated characters in the username.")

    if sum(ch.isdigit() for ch in local) >= 7:
        score += 10
        reasons.append("Many digits in the username.")

    if domain.endswith((".xyz", ".top", ".click", ".work")):
        score += 15
        reasons.append("Domain uses a TLD that deserves extra caution.")

    score = min(score, 100)
    if score >= 60:
        status = "High risk"
    elif score >= 20:
        status = "Review"
    else:
        status = "Low risk"

    if not reasons:
        reasons.append("No suspicious patterns were found by the basic checks.")

    return {"status": status, "score": score, "reasons": reasons}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    email = ""
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        result = check_email(email)
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO checks (email, status, score, reasons, checked_at) VALUES (?, ?, ?, ?, ?)",
                (email, result["status"], result["score"], "; ".join(result["reasons"]),
                 datetime.now(timezone.utc).isoformat())
            )
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT email, status, score, checked_at FROM checks ORDER BY id DESC LIMIT 10"
        ).fetchall()
    return render_template("index.html", result=result, email=email, history=rows)

@app.route("/health")
def health():
    return {"status": "ok", "service": "Fake Email Detector"}

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
