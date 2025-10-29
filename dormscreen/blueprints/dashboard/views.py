from flask import render_template
from flask_login import login_required
from . import bp

@bp.get("/")
@login_required
def home():
    return render_template("dashboard.html")

@bp.get("/history")
@login_required
def history():
    return render_template("history.html")
