import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.getenv("telegram bot token")
CHAT_ID = os.getenv("username")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    uid = data.get("uid", "").strip()

    if not name or not uid:
        return jsonify({
            "success": False,
            "message": "Name aur UID dono bharna zaroori hai."
        }), 400

    message = f"""🎮 SM ESPORTS MAHARASHTRA

🔥 NEW REGISTRATION

👤 Name: {name}
🆔 Free Fire UID: {uid}

📅 Tournament: 23/10/2026
⏰ Time: 6 PM - 12 AM
💰 Entry: ₹80/team

⚠️ Seat: Pending Confirmation
"""

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": message
            },
            timeout=10
        )

        if response.ok:
            return jsonify({
                "success": True,
                "message": "Registration submitted! Seat confirmation Telegram par milega."
            })

        return jsonify({
            "success": False,
            "message": "Telegram notification send nahi ho paya."
        }), 500

    except Exception:
        return jsonify({
            "success": False,
            "message": "Server error. Please try again."
        }), 500

if __name__ == "__main__":
    app.run()
