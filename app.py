from flask import Flask, request, jsonify
import requests
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

RASA_URL = "https://quote-recommendation-chatbot-6c54.onrender.com/webhooks/rest/webhook"

@app.route("/")
def home():
    return "Quote Chatbot Backend Running"

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = requests.post(
        RASA_URL,
        json={"sender": "user", "message": user_message}
    )

    rasa_response = response.json()

    if rasa_response:
        return jsonify({"reply": rasa_response[0]["text"]})
    else:
        return jsonify({"reply": "Sorry, I didn't understand."})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))