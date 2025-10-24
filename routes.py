# routes.py - blueprint for basic app routes: index, register, login, logout, health
from flask import Blueprint, render_template, current_app, redirect, url_for, request, flash
from flask_login import login_required, login_user, logout_user
import auth
from models import User

bp = Blueprint("main", __name__, template_folder="templates")


@bp.route("/")
def index():
    return render_template("base.html", message="App is running (SQL Server)")


@bp.route("/health")
def health():
    return {"status": "ok"}


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role", "employee")
        if not (full_name and email and password):
            flash("Please provide name, email and password", "danger")
            return redirect(url_for("main.register"))
        session = current_app.DBSession()
        try:
            existing = session.query(User).filter_by(Email=email).first()
            if existing:
                flash("Email already registered", "warning")
                return redirect(url_for("main.register"))
            # create a basic employee id from email local-part to satisfy model constraint
            employee_id = email.split("@")[0]
            auth.create_user(session, full_name, employee_id, email, password, role_id=1)
            flash("Registration successful. Please log in.", "success")
            return redirect(url_for("main.login"))
        finally:
            session.close()
    return render_template("create_ticket.html")  # reuse create_ticket template for simple form


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        session = current_app.DBSession()
        try:
            userobj = auth.authenticate(session, email, password)
            if userobj:
                login_user(userobj)
                flash("Logged in successfully.", "success")
                return redirect(url_for("main.index"))
            flash("Invalid credentials", "danger")
            return redirect(url_for("main.login"))
        finally:
            session.close()
    return render_template("dashboard_employee.html")  # reuse dashboard template for login form


@bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out", "info")
    return redirect(url_for("main.index"))
