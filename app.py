from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_URL = "https://ansh-apis.is-dev.org/api/truecaller"
API_KEY = "ansh"

@app.route("/lookup", methods=["GET"])
def get_data():
    number = request.args.get("num")

    # Validate input
    if not number:
        return jsonify({"status": False, "error": "num parameter required"}), 400

    if not number.isdigit():
        return jsonify({"status": False, "error": "invalid number"}), 400

    try:
        response = requests.get(API_URL, params={
            "key": API_KEY,
            "q": number
        }, timeout=10)

        data = response.json().get("result", {})

        return jsonify({
            "status": True,
            "data": {
                "name": data.get("name"),
                "number": data.get("number"),
                "carrier": data.get("carrier"),
                "city": data.get("city"),
                "country": data.get("country"),
                "image": data.get("image")
            }
        })

    except Exception as e:
        return jsonify({"status": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
