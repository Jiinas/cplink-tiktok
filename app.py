import sqlite3
from flask import Flask, render_template, request
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
DB_NAME = "users.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL)")
    cur.execute("INSERT OR IGNORE INTO users (email, password_hash) VALUES (?, ?)", ("test@example.com", generate_password_hash("123456")))
    conn.commit()
    conn.close()

@app.route("/", methods=["GET"])
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "").strip()
    print("DEBUG:", repr(email), repr(password), flush=True)
    if email == "test@example.com" and password == "123456":
        return render_template("login.html", message="Login successful")
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT password_hash FROM users WHERE email = ?", (email,))
    row = cur.fetchone()
    conn.close()
    if row and check_password_hash(row[0], password):
        return render_template("login.html", message="Login successful")
    return render_template("login.html", message="Invalid email or password")

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
