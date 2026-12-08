import os
from flask import Flask, render_template
from models import db, Reservation, Admin

app = Flask(__name__)

database_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),"reservations.db")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

def get_cost_matrix():
    return [[100, 75, 50, 100] for row in range(12)]

def get_seating_chart():
    seating_chart = []

    for row in range(12):
        seating_chart.append(["O", "O", "O", "O"])

    reservations = Reservation.query.all()

    for reservation in reservations:
        row = reservation.seatRow
        column = reservation.seatColumn
        seating_chart[row][column] = "X"
    return seating_chart

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/reserve")
def reserve():
    seating_chart = get_seating_chart()
    cost_matrix = get_cost_matrix()

    return render_template(
        "reservation.html",
        seating_chart=seating_chart,
        cost_matrix=cost_matrix)

@app.route("/admin/login")
def admin_login():
    return render_template("admin_login.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)