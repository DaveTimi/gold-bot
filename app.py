from flask import Flask
import requests

app = Flask(__name__)

def get_gold_price():
    try:
        url = "https://api.gold-api.com/price/XAU"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return data.get("price", "Unknown")

        return "API Error"

    except Exception as e:
        return str(e)

@app.route("/")
def home():
    price = get_gold_price()

    return f"""
    <html>
    <head>
        <title>Gold Bot</title>
    </head>
    <body>
        <h1>Gold Trading Bot</h1>
        <h2>XAUUSD Monitor</h2>
        <h3>Current Gold Price: {price}</h3>
        <p>Status: Running ✅</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
