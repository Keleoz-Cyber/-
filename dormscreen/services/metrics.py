from sqlalchemy import func
from extensions import db
from models.sensor import Sensor
from models.reading import SensorReading
from models.alert import AlertEvent
from datetime import datetime, timedelta

def overview_kpi(building_id=None):
    since = datetime.utcnow() - timedelta(minutes=10)
    q = db.session.query(Sensor.type, func.avg(SensorReading.value))\
        .join(SensorReading, Sensor.id == SensorReading.sensor_id)\
        .filter(SensorReading.ts >= since)
    if building_id:
        q = q.filter(Sensor.room.has(building_id=building_id))
    q = q.group_by(Sensor.type).all()
    return {"avg": {t: round(float(a),2) for t, a in q}}

def top_rooms(metric="co2", limit=10):
    since = datetime.utcnow() - timedelta(minutes=10)
    sub = db.session.query(
        Sensor.room_id.label("rid"),
        func.avg(SensorReading.value).label("avgv")
    ).join(SensorReading, Sensor.id == SensorReading.sensor_id)\
     .filter(Sensor.type == metric, SensorReading.ts >= since)\
     .group_by(Sensor.room_id).subquery()
    rows = db.session.query(sub.c.rid, sub.c.avgv)\
        .order_by(sub.c.avgv.desc()).limit(limit).all()
    return [{"room_id": rid, "avg": round(float(v),2)} for rid, v in rows]

def timeseries_data(room_id, metric, hours=24, step="10m"):
    if not room_id:
        return {"points": []}

    since = datetime.utcnow() - timedelta(hours=hours)

    # 用 MySQL 的 DATE_FORMAT，把分桶表达式命名为 bucket
    bucket = func.date_format(SensorReading.ts, "%Y-%m-%d %H:%i:00").label("bucket")
    avgv   = func.avg(SensorReading.value).label("avgv")

    q = (
        db.session.query(bucket, avgv)
        .join(Sensor, Sensor.id == SensorReading.sensor_id)
        .filter(
            Sensor.type == metric,
            Sensor.room_id == room_id,
            SensorReading.ts >= since,
        )
        .group_by(bucket)     # ← 对表达式本身分组
        .order_by(bucket)     # ← 对表达式本身排序
    )

    pts = [[t, round(float(v), 2)] for t, v in q.all()]
    return {"points": pts}

def open_alerts():
    rows = AlertEvent.query.filter_by(status="open")\
        .order_by(AlertEvent.start_ts.desc()).limit(20).all()
    return [{"msg": r.msg, "room_id": r.room_id, "ts": r.start_ts.isoformat()} for r in rows]
