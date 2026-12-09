from flask import Flask, render_template, redirect, url_for, flash
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quote_generator_secret"

DATABASE = "quotes.db"


# Connect to SQLite database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL UNIQUE,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route("/")
def home():
    conn = get_db_connection()

    history = conn.execute("""
        SELECT * FROM history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    latest_quote = history[0] if history else None

    return render_template(
        "index.html",
        history=history,
        latest_quote=latest_quote
    )

    

# Generate a new quote
@app.route("/generate", methods=["POST"])
def generate_quote():

    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        quote_text = data["quote"]
        author = data["author"]

        conn = get_db_connection()

        conn.execute("""
            INSERT OR IGNORE INTO history
            (text, author, fetched_at)
            VALUES (?, ?, ?)
        """, (
            quote_text,
            author,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    except requests.RequestException:
        flash("Sorry! Unable to fetch a quote. Please try again.")

    except (ValueError, KeyError):
        flash("Sorry! The quote service returned invalid data.")

    return redirect(url_for("home"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)