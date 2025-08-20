from flask import Flask, render_template, jsonify, flash
import random

app = Flask(__name__, template_folder="../frontend")
app.secret_key = "supersecret" 

user_count = 100

@app.route("/")
def index():
    return render_template("index.html", count=user_count)

@app.route("/api/users/count")
def get_user_count():
    global user_count
    change = random.choice([-1, 0, 1])
    if change == 1:
        flash(" New user joined!")
    user_count = max(0, user_count + change)
    return jsonify({"count": user_count})

if __name__ == "__main__":
    app.run(debug=False)

