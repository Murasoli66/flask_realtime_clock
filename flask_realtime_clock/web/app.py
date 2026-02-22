from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    # Send current time when page loads
    current_time = datetime.now().strftime("%y-%m-%d ----- %H:%M:%S")
    return render_template("index.html", current_time=current_time)

if __name__ == "__main__":
    app.run(debug=True)
