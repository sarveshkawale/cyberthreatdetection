from flask import Flask, render_template, jsonify
from database import init_db, fetch_history
from log_monitor import run_analysis

app = Flask(__name__)
init_db()

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/status")
def status():
    run_analysis()
    history = fetch_history(1)
    return jsonify({
        "probability": history[0][1]
    })

@app.route("/api/history")
def history():
    data = fetch_history()
    return jsonify(data)

@app.route("/analyze")
def analyze_api():
    probability, risk, solution = run_analysis()
    return jsonify({
        "probability": probability,
        "risk": risk,
        "solution": solution
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT",
                              5000))
    app.run(host="0.0.0.0",port=5000,debug=True)

