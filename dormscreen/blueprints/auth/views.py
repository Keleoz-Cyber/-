from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from . import bp
from models.user import User

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = User.query.filter_by(username=request.form["username"]).first()
        if u and u.check_password(request.form["password"]):
            login_user(u)
            return redirect(url_for("dashboard.home"))
        flash("用户名或密码错误")
    return render_template("login.html")

@bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
