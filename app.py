from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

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
    app.run(port=5000)