from flask import Flask, render_template, request, jsonify
import os
import requests
from dotenv import load_dotenv
   
# Load .env locally (for local testing)
load_dotenv()

app = Flask(__name__)

# Get API key from environment
API_KEY = os.getenv("OPENROUTER_API_KEY")
print("API Key Loaded:",API_KEY[:10])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message")

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Refer": "http://localhost:5000",
                "X-Title": "AI Chatbot Project"
            },
            json={
                "model": "openrouter/auto",
                "messages": [{"role": "user", "content": user_message}]
            }
        )
        result = response.json()

        if "choices" in result:
            reply = result["choices"][0]["message"]["content"]
            return jsonify({"reply": reply})
        else:
            return jsonify({"error": result}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)