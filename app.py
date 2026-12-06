from flask import Flask, request
import json, datetime

app = Flask(__name__)

@app.route("/log")
def log():
    data = {
        "time": str(datetime.datetime.now()),
        "ip": request.headers.get("CF-Connecting-IP") or request.remote_addr,
        "cf_ip": request.remote_addr,
        "user_agent": request.headers.get("User-Agent"),
        "referer": request.headers.get("Referer"),
        "headers": dict(request.headers),
        "accept_lang": request.headers.get("Accept-Language"),
    }
    print(json.dumps(data, indent=2))
    return "ok"

app.run(host="0.0.0.0", port=5000)
