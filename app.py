import pickle
import pandas as pd
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>AI Phishing Detection</title>
<style>
body {
    font-family: Arial;
    background: #101827;
    color: white;
    text-align: center;
    padding: 70px 20px;
}
.container {
    background: #1e293b;
    padding: 40px;
    border-radius: 15px;
    max-width: 550px;
    margin: auto;
}
input {
    padding: 14px;
    width: 85%;
    border-radius: 8px;
    border: none;
}
button {
    padding: 14px 30px;
    margin-top: 20px;
    background: #06b6d4;
    border: none;
    border-radius: 8px;
    cursor: pointer;
}
.result {
    margin-top: 25px;
    font-size: 20px;
}
</style>
</head>
<body>
<div class="container">
<h1>🛡️ AI Phishing Detection</h1>
<p>Check whether a website is safe or potentially phishing.</p>
<form method="POST">
<input name="url" placeholder="Enter website URL" required>
<br>
<button type="submit">Check Website</button>
</form>
<div class="result">{{ result }}</div>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        url = request.form["url"]
        result = "URL received: " + url

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)