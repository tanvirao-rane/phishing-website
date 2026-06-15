from flask import Flask, render_template, request
import re

app = Flask(__name__)

SUSPICIOUS_WORDS = ["login", "verify", "bank", "update", "password"]

def check_url(url):

    result = []

    if not url.startswith("https"):
        result.append("⚠ Not secure (No HTTPS)")

    for word in SUSPICIOUS_WORDS:
        if word in url.lower():
            result.append(f"⚠ Suspicious word found: {word}")

    if len(url) > 75:
        result.append("⚠ URL too long (possible phishing)")

    if not result:
        result.append("✔ Safe URL (Basic Check)")

    return result


@app.route("/", methods=["GET", "POST"])
def home():
    result = []

    if request.method == "POST":
        url = request.form["url"]
        result = check_url(url)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)