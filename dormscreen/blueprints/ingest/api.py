from flask import request, jsonify
from . import bp
from extensions import db
from models.sensor import Sensor
from models.reading import SensorReading
from services.alerts import check_rules

@bp.post("/ingest")
def ingest():
    data = request.get_json(force=True)
    sn = data["sn"]; v = float(data["value"])
    s = Sensor.query.filter_by(sn=sn).first()
    if not s:
        return jsonify(ok=False, error="Unknown sensor"), 404
    rec = SensorReading(sensor_id=s.id, ts=data.get("ts"), value=v)
    db.session.add(rec); db.session.commit()
    check_rules(sensor=s, value=v)
    return jsonify(ok=True)
