from flask import Flask, request, jsonify
import json
from datetime import datetime
import os

app = Flask(__name__)

spam_words = ["win", "free", "prize", "money", "offer", "click", "urgent", "lottery"]

HISTORY_FILE = "history.json"

# Initialize JSON file
if not os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "w") as f:
        json.dump([], f)

def check_spam(msg):
    words = msg.lower().split()
    return any(word in spam_words for word in words)

@app.route("/check", methods=["POST"])
def check_message():
    data = request.json
    msg = data.get("message", "")

    result = "Spam" if check_spam(msg) else "Not Spam"

    # Save history
    entry = {
        "message": msg,
        "result": result,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)

    history.append(entry)

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

    return jsonify(entry)


@app.route("/history", methods=["GET"])
def get_history():
    with open(HISTORY_FILE, "r") as f:
        return jsonify(json.load(f))


@app.route("/delete", methods=["DELETE"])
def delete_history():
    with open(HISTORY_FILE, "w") as f:
        json.dump([], f)
    return jsonify({"message": "History cleared"})


if __name__ == "__main__":
    app.run(debug=True)