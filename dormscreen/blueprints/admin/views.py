from flask import render_template, request, redirect, url_for
from flask_login import login_required, current_user
from extensions import db
from . import bp
from models.building import Building
from models.room import Room
from models.sensor import Sensor

def admin_required():
    return current_user.is_authenticated and current_user.role == "admin"

@bp.before_request
def check_admin():
    # 允许静态文件和登录页之外的访问控制
    if not admin_required() and request.endpoint and not request.endpoint.endswith("static"):
        return "需要管理员权限", 403

# ---- Buildings ----
@bp.get("/buildings")
@login_required
def buildings():
    items = Building.query.order_by(Building.id.desc()).all()
    return render_template("admin_buildings.html", items=items)

@bp.post("/buildings")
@login_required
def create_building():
    db.session.add(Building(name=request.form["name"], campus=request.form.get("campus","")))
    db.session.commit()
    return redirect(url_for("admin.buildings"))

@bp.post("/buildings/<int:bid>/delete")
@login_required
def delete_building(bid):
    Building.query.filter_by(id=bid).delete()
    db.session.commit()
    return redirect(url_for("admin.buildings"))

# ---- Rooms ----
@bp.get("/rooms")
@login_required
def rooms():
    items = Room.query.order_by(Room.id.desc()).all()
    buildings = Building.query.all()
    return render_template("admin_rooms.html", items=items, buildings=buildings)

@bp.post("/rooms")
@login_required
def create_room():
    db.session.add(Room(
        building_id=int(request.form["building_id"]),
        name=request.form["name"],
        floor=request.form.get("floor", None)
    ))
    db.session.commit()
    return redirect(url_for("admin.rooms"))

@bp.post("/rooms/<int:rid>/delete")
@login_required
def delete_room(rid):
    Room.query.filter_by(id=rid).delete()
    db.session.commit()
    return redirect(url_for("admin.rooms"))

# ---- Sensors ----
@bp.get("/sensors")
@login_required
def sensors():
    items = Sensor.query.order_by(Sensor.id.desc()).all()
    rooms = Room.query.all()
    return render_template("admin_sensors.html", items=items, rooms=rooms)

@bp.post("/sensors")
@login_required
def create_sensor():
    db.session.add(Sensor(
        room_id=int(request.form["room_id"]),
        type=request.form["type"],
        sn=request.form["sn"],
        unit=request.form.get("unit","")
    ))
    db.session.commit()
    return redirect(url_for("admin.sensors"))

@bp.post("/sensors/<int:sid>/delete")
@login_required
def delete_sensor(sid):
    Sensor.query.filter_by(id=sid).delete()
    db.session.commit()
    return redirect(url_for("admin.sensors"))
