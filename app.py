import sqlite3
from datetime import datetime

from flask import Flask, jsonify, render_template, request

from email_generator import EmailGeneratorError, generate_email

app = Flask(__name__)

DATABASE = "email_history.db"


def init_db():
    connection = sqlite3.connect(DATABASE)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS email_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recipient_name TEXT NOT NULL,
            sender_name TEXT NOT NULL,
            purpose TEXT NOT NULL,
            tone TEXT NOT NULL,
            details TEXT,
            subject TEXT NOT NULL,
            body TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    recipient_name = (data.get("recipient_name") or "").strip()
    sender_name = (data.get("sender_name") or "").strip()
    purpose = (data.get("purpose") or "").strip()
    tone = (data.get("tone") or "").strip()
    details = (data.get("details") or "").strip()

    if not recipient_name:
        return jsonify({"error": "Recipient name is required."}), 400

    if not sender_name:
        return jsonify({"error": "Sender name is required."}), 400

    if not purpose:
        return jsonify({"error": "Purpose is required."}), 400

    if not tone:
        return jsonify({"error": "Please select a tone."}), 400

    valid_tones = {"Professional", "Friendly", "Formal", "Casual"}

    if tone not in valid_tones:
        return jsonify({"error": "Please select a valid tone."}), 400

    try:
        result = generate_email(
            recipient_name=recipient_name,
            sender_name=sender_name,
            purpose=purpose,
            tone=tone,
            details=details,
        )
    except EmailGeneratorError as error:
        return jsonify({"error": str(error)}), 503

    connection = sqlite3.connect(DATABASE)

    connection.execute(
        """
        INSERT INTO email_history (
            recipient_name,
            sender_name,
            purpose,
            tone,
            details,
            subject,
            body,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            recipient_name,
            sender_name,
            purpose,
            tone,
            details,
            result["subject"],
            result["body"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )

    connection.commit()
    connection.close()

    return jsonify(result)


@app.route("/history", methods=["GET"])
def history():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    emails = connection.execute(
        """
        SELECT *
        FROM email_history
        ORDER BY id DESC
        """
    ).fetchall()

    connection.close()

    return jsonify([dict(email) for email in emails])


@app.route("/history/<int:email_id>", methods=["GET"])
def history_detail(email_id):
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    email = connection.execute(
        """
        SELECT *
        FROM email_history
        WHERE id = ?
        """,
        (email_id,),
    ).fetchone()

    connection.close()

    if email is None:
        return jsonify({"error": "Email not found."}), 404

    return jsonify(dict(email))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)