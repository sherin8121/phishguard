from flask import Flask, render_template, request
from detector import analyze_url
from database import init_db, save_scan, get_recent_scans

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    entered_url = ""
    if request.method == "POST":
        entered_url = request.form.get("url", "").strip()
        result = analyze_url(entered_url)
        if result.get("valid"):
            save_scan(entered_url, result["score"], result["risk"])
    history = get_recent_scans()
    return render_template("index.html", result=result, entered_url=entered_url, history=history)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
