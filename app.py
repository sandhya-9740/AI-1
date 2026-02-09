from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
print("API KEY LOADED:", bool(OPENROUTER_API_KEY))

@app.route("/", methods=["GET"])
def home():
    return "Backend is running successfully 🚀"

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        print("Received:", data)

        if not data or "message" not in data:
            return jsonify({"reply": "No message received"}), 400

        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "AI Chatbot"
        }

        payload = {
            "model": "mistralai/mistral-7b-instruct",
            "messages": [
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": data["message"]}
            ]
        }

        response = requests.post(url, headers=headers, json=payload)
        result = response.json()

        print("OpenRouter full response:", result)

        if "error" in result:
            return jsonify({"reply": result["error"]["message"]}), 500

        reply = result["choices"][0]["message"]["content"]
        return jsonify({"reply": reply})

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({"reply": "Server error occurred"}), 500

if __name__ == "__main__":
    app.run(debug=True)