from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    with open("logs/waf_logs.txt") as f:
        return "<pre>" + f.read() + "</pre>"

app.run(debug=True)
