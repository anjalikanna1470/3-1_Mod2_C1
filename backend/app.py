from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import requests

load_dotenv()

app = Flask(__name__)
CORS(app)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "message": "Customer Support Chatbot backend is running"
    })


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "success": False,
                "message": "Please enter a message."
            }), 400

        if not GROQ_API_KEY:
            return jsonify({
                "success": False,
                "message": "Groq API key is not configured."
            }), 500

        system_prompt = """
You are a helpful Customer Support Chatbot.

Your job is to detect the user's intent and provide a clear,
professional and friendly response.

Common intents include:
- greeting
- order_status
- refund
- payment
- product_information
- technical_support
- account_help
- cancellation
- complaint
- contact_support

Return the response in this format:

Intent: <detected intent>
Response: <helpful response>

If the user's question does not match a known intent,
use:

Intent: fallback
Response: <polite clarification or support response>
"""

        payload = {
            "model": os.getenv(
                "GROQ_MODEL",
                "openai/gpt-oss-20b"
            ),
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "temperature": 0.3
        }

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        print("DEBUG MODEL:", payload["model"])
        print("DEBUG API KEY EXISTS:", bool(os.getenv("GROQ_API_KEY")))

        response = requests.post(
            GROQ_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:
            return jsonify({
                "success": False,
                "message": "Unable to get a response from the AI service.",
                "details": response.text
            }), response.status_code

        result = response.json()

        ai_response = result["choices"][0]["message"]["content"]

        return jsonify({
            "success": True,
            "message": ai_response
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "success": False,
            "message": "The AI service took too long to respond."
        }), 504

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )