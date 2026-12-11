import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, session
from models import db, Reservation, Admin
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)

database_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reservations.db")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    with db.engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS unique_seat "
            "ON reservations (seatRow, seatColumn)")

        connection.exec_driver_sql(
            "CREATE UNIQUE INDEX IF NOT EXISTS unique_code "
            "ON reservations (eTicketNumber)")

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

def generate_reservation_code():
    code = uuid.uuid4().hex[:8].upper()

    while Reservation.query.filter_by(eTicketNumber=code).first():
        code = uuid.uuid4().hex[:8].upper()

    return code

def calculate_total_sales():
    cost_matrix = get_cost_matrix()
    reservations = Reservation.query.all()
    total_sales = 0

    for reservation in reservations:
        row = reservation.seatRow
        column = reservation.seatColumn
        total_sales += cost_matrix[row][column]
    return total_sales

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    seating_chart = get_seating_chart()
    cost_matrix = get_cost_matrix()

    error = None
    confirmation = None

    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        seat_row = request.form.get("seat_row", "")
        seat_column = request.form.get("seat_column", "")

        if not first_name or not last_name:
            error = "Please enter your first and last name."

        elif seat_row not in [str(row) for row in range(1, 13)]:
            error = "Please select a valid seat row."

        elif seat_column not in ["A", "B", "C", "D"]:
            error = "Please select a valid seat column."

        else:
            row = int(seat_row) - 1
            column = ["A", "B", "C", "D"].index(seat_column)

            existing_reservation = Reservation.query.filter_by(
                seatRow=row,
                seatColumn=column).first()

            if existing_reservation:
                error = "This seat is already reserved. Please select another seat."

            else:
                reservation_code = generate_reservation_code()

                new_reservation = Reservation(
                    passengerName=first_name + " " + last_name,
                    seatRow=row,
                    seatColumn=column,
                    eTicketNumber=reservation_code)

                try:
                    db.session.add(new_reservation)
                    db.session.commit()

                except SQLAlchemyError:
                    db.session.rollback()
                    error = "Unable to save reservation. Please try again."

                else:
                    confirmation = (
                        f"Reservation successful! "
                        f"Seat: {seat_row}{seat_column}. "
                        f"Reservation code: {reservation_code}")
                    
                    seating_chart = get_seating_chart()

    return render_template(
        "reservation.html",
        seating_chart=seating_chart,
        cost_matrix=cost_matrix,
        error=error,
        confirmation=confirmation)

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        admin = Admin.query.filter_by(username=username).first()

        if admin and admin.password == password:
            session.clear()
            session["admin"] = admin.username

            return redirect(url_for("admin_dashboard"))

        return render_template(
            "admin_login.html",
            error="Invalid username or password.")
    
    return render_template("admin_login.html")

@app.route("/admin/dashboard")
def admin_dashboard():
    if "admin" not in session:
        return redirect(url_for("admin_login"))

    seating_chart = get_seating_chart()
    cost_matrix = get_cost_matrix()
    total_sales = calculate_total_sales()
    reservations = Reservation.query.all()

    reserved_seats = len(reservations)
    available_seats = 48 - reserved_seats

    return render_template(
        "admin_dashboard.html",
        username=session["admin"],
        seating_chart=seating_chart,
        cost_matrix=cost_matrix,
        total_sales=total_sales,
        reservations=reservations,
        reserved_seats=reserved_seats,
        available_seats=available_seats)

@app.route("/admin/delete/<int:reservation_id>", methods=["POST"])
def delete_reservation(reservation_id):
    if "admin" not in session:
        return redirect(url_for("admin_login"))
    reservation = Reservation.query.get_or_404(reservation_id)

    try:
        db.session.delete(reservation)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        return "Unable to delete reservation. Please try again.", 500

    return redirect(url_for("admin_dashboard"))

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
