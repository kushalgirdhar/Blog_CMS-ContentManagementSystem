from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import check_password_hash
from models import User
from extensions import db

auth_bp = Blueprint("auth", __name__)   # ← name the variable auth_bp

@auth_bp.get("/login")
def login():
    return render_template("auth.html", mode="login")

@auth_bp.post("/login")
def login_post():
    email = request.form.get("email","").strip().lower()
    password = request.form.get("password","")
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        flash("Incorrect email or password.")
        return redirect(url_for("auth.login"))
    login_user(user)  # session-only login, no remember checkbox
    return redirect(url_for("main.home"))

@auth_bp.get("/signup")
def signup():
    return render_template("auth.html", mode="signup")

@auth_bp.post("/signup")
def signup_post():
    name = request.form.get("name","").strip()
    email = request.form.get("email","").strip().lower()
    password = request.form.get("password","")

    if User.query.filter_by(email=email).first():
      flash("Email already exists. Go to login.")
      return redirect(url_for("auth.signup"))
    user = User(name=name, email=email)
    user.set_password(password)
    db.session.add(user); db.session.commit()
    flash("Account created. Please login.")
    return redirect(url_for("auth.login"))

@auth_bp.post("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
