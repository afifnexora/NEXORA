from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

CREATOR = "Afif Ahsan"

def get_reply(text):
    msg = text.lower().strip()

    if msg in ["hello", "hi", "hey"]:
        return "Hello! Welcome to NEXORA AI."

    if "who created you" in msg or "তোমাকে কে তৈরি" in msg:
        return f"I was created by {CREATOR}, Founder of NEXORA."

    if "your name" in msg or "তোমার নাম" in msg:
        return "My name is NEXORA AI."

    if "how are you" in msg or "কেমন আছ" in msg:
        return "আমি ভালো আছি! তোমাকে কীভাবে সাহায্য করতে পারি?"

    if "thank" in msg or "ধন্যবাদ" in text:
        return "তোমাকে স্বাগতম!"

    return "আমি NEXORA AI। আমি এখনো শিখছি!"

@app.route("/")
def home():
    return "NEXORA AI Backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"reply": "Please enter a message."}), 400

    return jsonify({"reply": get_reply(message)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
