"""My Expenses: a small expense tracker built for the DevSecOps series."""
import os
import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

SECRET_KEY = "q7Vt2mXc9LrB4sKd8WzN1pYh6GfJ3eTa"

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY
app.config["DB_PATH"] = os.environ.get("DB_PATH", "expenses.db")

SAMPLE_EXPENSES = [
    ("Groceries", 1850, "Weekly shopping", 0),
    ("Travel", 1430, "Train tickets", 0),
    ("Movies", 1000, "Weekend show", 0),
    ("Surprise party", 5200, "Don't tell Priya!", 1),
]


def get_db():
    db = sqlite3.connect(app.config["DB_PATH"])
    db.row_factory = sqlite3.Row
    return db


def init_db():
    """Create the table and add sample data the first time the app runs."""
    with get_db() as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS expenses ("
            "id INTEGER PRIMARY KEY, title TEXT, amount INTEGER,"
            " note TEXT, private INTEGER)"
        )
        if db.execute("SELECT COUNT(*) FROM expenses").fetchone()[0] == 0:
            db.executemany(
                "INSERT INTO expenses (title, amount, note, private)"
                " VALUES (?, ?, ?, ?)",
                SAMPLE_EXPENSES,
            )


@app.get("/")
def home():
    """Show expenses. Private ones stay hidden."""
    search = request.args.get("search", "")
    query = (
        "SELECT * FROM expenses WHERE private = 0"
        f" AND title LIKE '%{search}%'"
    )
    with get_db() as db:
        expenses = db.execute(query).fetchall()
        hidden = db.execute(
            "SELECT COUNT(*) FROM expenses WHERE private = 1"
        ).fetchone()[0]
    total = sum(e["amount"] for e in expenses)
    return render_template(
        "index.html", expenses=expenses, total=total, hidden=hidden, search=search
    )


@app.post("/add")
def add_expense():
    """Check what the user typed, then save it."""
    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "")

    if not title or not amount.isdigit():
        flash("Please enter a name and a whole number.")
        return redirect(url_for("home"))

    with get_db() as db:
        db.execute(
            "INSERT INTO expenses (title, amount, note, private)"
            " VALUES (?, ?, ?, ?)",
            (
                title,
                int(amount),
                request.form.get("note", ""),
                1 if request.form.get("private") else 0,
            ),
        )
    return redirect(url_for("home"))


@app.get("/health")
def health():
    """A quick 'are you okay?' check for Docker."""
    return {"status": "ok"}


init_db()
