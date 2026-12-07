import os
from flask import Flask, render_template
from models import db, Reservation, Admin

app = Flask(__name__)

database_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "reservations.db")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/reserve")
def reserve():
    return render_template("reservation.html")

def admin_login():
    return render_template("admin_login.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)