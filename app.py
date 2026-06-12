import requests
from flask import Flask, render_template, send_file, jsonify, request

app = Flask(__name__)


@app.route("/manifest.json")
def serve_manifest():
    return send_file("manifest.json", mimetype="application/manifest+json")


@app.route("/sw.js")
def serve_sw():
    return send_file("sw.js", mimetype="application/javascript")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/send", methods=["POST"])
def send_message():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    msg = data.get("msg")
    requests.post(
        "http://192.168.0.234:7200/zach_alerts",
        data=msg,
        headers={"Title": "Needed!", "Priority": "urgent", "Tags": "Lauren,baby"},
    )
    print(f"Rec:{msg}")

    return jsonify({"status": "Success"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
