import os
import requests
from flask import Flask, render_template_string
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

PORT = int(os.getenv("PORT", 3000))
DEV_API_URL = os.getenv("DEV_API_URL", "http://backend-dev:3001/dev")
PROD_API_URL = os.getenv("PROD_API_URL", "http://backend-prod:3002/prod")
DEV_API_KEY = os.getenv("DEV_API_KEY")
PROD_API_KEY = os.getenv("PROD_API_KEY")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Multi-Env Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f4f4f9; }
        .card { background: white; padding: 20px; margin-bottom: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { color: #333; }
        pre { background: #eee; padding: 10px; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>Multi-Environment Dashboard</h1>
    <div class="card">
        <h2>Development Backend (:3001/dev)</h2>
        <pre>{{ dev_data }}</pre>
    </div>
    <div class="card">
        <h2>Production Backend (:3002/prod)</h2>
        <pre>{{ prod_data }}</pre>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    try:
        dev_data = requests.get(DEV_API_URL, headers={"X-API-Key": DEV_API_KEY}, timeout=3).json()
    except Exception as e:
        dev_data = {"error": str(e)}

    try:
        prod_data = requests.get(PROD_API_URL, headers={"X-API-Key": PROD_API_KEY}, timeout=3).json()
    except Exception as e:
        prod_data = {"error": str(e)}

    return render_template_string(HTML_TEMPLATE, dev_data=dev_data, prod_data=prod_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)

