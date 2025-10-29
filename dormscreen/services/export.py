from io import StringIO
from models.sensor import Sensor
from models.reading import SensorReading
from extensions import db

def export_readings_csv(room_id, metric, start, end):
    q = db.session.query(SensorReading.ts, SensorReading.value)\
        .join(Sensor, Sensor.id == SensorReading.sensor_id)\
        .filter(Sensor.room_id == room_id, Sensor.type == metric)
    if start: q = q.filter(SensorReading.ts >= start)
    if end:   q = q.filter(SensorReading.ts <= end)
    q = q.order_by(SensorReading.ts.asc())

    out = StringIO()
    out.write("timestamp,value\n")
    for ts, val in q.all():
        out.write(f"{ts.isoformat()},{val}\n")
    return out.getvalue()
