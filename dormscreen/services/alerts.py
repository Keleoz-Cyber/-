from datetime import datetime, timedelta
from extensions import db
from models.alert import AlertRule, AlertEvent
from models.reading import SensorReading

def check_rules(sensor, value):
    rules = AlertRule.query.filter_by(sensor_type=sensor.type, enabled=True).all()
    now = datetime.utcnow()
    for r in rules:
        ok = False
        if r.op == ">" and value > (r.threshold_low or 0): ok = True
        if r.op == "<" and value < (r.threshold_low or 0): ok = True
        if r.op == "between" and (r.threshold_low or -1e9) <= value <= (r.threshold_high or 1e9): ok = True
        if not ok: continue

        # 简单持续判断：最近 duration_sec 内是否有足够读数
        if r.duration_sec:
            since = now - timedelta(seconds=r.duration_sec)
            cnt = SensorReading.query.filter(
                SensorReading.sensor_id == sensor.id,
                SensorReading.ts >= since
            ).count()
            if cnt < max(1, r.duration_sec // 30):
                continue

        # 避免重复
        exist = AlertEvent.query.filter_by(sensor_id=sensor.id, status="open").first()
        if not exist:
            db.session.add(AlertEvent(
                room_id=sensor.room_id, sensor_id=sensor.id, sensor_type=sensor.type,
                start_ts=now, severity="warn", msg=f"{sensor.type.upper()} 超阈值: {value}"
            ))
            db.session.commit()
