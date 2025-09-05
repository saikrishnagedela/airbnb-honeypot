import os
import logging
from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Logging setup
logging.basicConfig(
    filename=app.config["LOG_FILE"],
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -----------------------
# Routes
# -----------------------

# Homepage
@app.route("/")
def index():  # function name must match url_for('index')
    logging.info("Visited home page")
    return render_template("index.html")


# Login page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        password = request.form.get("password")
        remember = request.form.get("remember")
        logging.warning(f"Login attempt - Username: {user}, Password: {password}, Remember: {remember}")
        flash("Invalid login credentials", "danger")
        return redirect(url_for("login"))
    return render_template("login.html")


# Listings page
@app.route("/listings")
def listings():
    logging.info("Visited listings page")
    return render_template("listings.html")


# Booking page
@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        details = dict(request.form)
        logging.warning(f"Booking attempt with data: {details}")
        flash("Booking failed! Please try again later.", "danger")
        return redirect(url_for("booking"))
    return render_template("booking.html")


# Error page
@app.errorhandler(404)
def page_not_found(e):
    logging.error("404 Error - Page not found")
    return render_template("error.html"), 404


# -----------------------
# Run the app
# -----------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
