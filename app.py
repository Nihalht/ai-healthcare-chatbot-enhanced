from flask import Flask, render_template, request, jsonify
from src.chat import chatbot_response
import os

import logging

# Configure logging
logging.basicConfig(filename='app.log', level=logging.INFO, 
                    format='%(asctime)s %(levelname)s: %(message)s')

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        msg = request.form["msg"]
        logging.info(f"User Request: {msg}")
        resp_data = chatbot_response(msg)
        response_text = resp_data["response"]
        response_image = resp_data["image"]
        
        logging.info(f"Bot Response: {response_text}")
        return jsonify({"response": response_text, "image": response_image})
    except Exception as e:
        logging.error(f"Error processing request: {e}")
        return jsonify({"response": "Internal Server Error. Please try again later."}), 500

if __name__ == "__main__":
    app.run(debug=True, port=9999, host='0.0.0.0')
