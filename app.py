from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS members(
        id INTEGER PRIMARY KEY,
        name TEXT,
        available INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM members")
    count = cur.fetchone()[0]

    if count == 0:
        members = [
            (1, "Alex", 1),
            (2, "Emma", 0),
            (3, "John", 1),
            (4, "Sophia", 0)
        ]

        cur.executemany(
            "INSERT INTO members VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():

    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM members")
    members = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        members=members
    )

@app.route("/toggle/<int:id>")
def toggle(id):

    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE members
        SET available =
        CASE
        WHEN available = 1 THEN 0
        ELSE 1
        END
        WHERE id=?
        """,
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)