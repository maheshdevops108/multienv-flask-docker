import os
from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

MONGO_URI = os.getenv("MONGO_URI")
PORT = int(os.getenv("PORT", 3001))

@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    return response

@app.route("/dev", methods=["GET"])
def dev_status():
    db_status = "Not configured"
    if MONGO_URI and "your_dev_mongodb_uri" not in MONGO_URI:
        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
            client.admin.command("ping")
            db_status = "Connected"
        except Exception as e:
            db_status = f"Error: {str(e)}"

    return jsonify({
        "environment": "development",
        "port": PORT,
        "database": db_status,
        "message": "Development API is running"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
