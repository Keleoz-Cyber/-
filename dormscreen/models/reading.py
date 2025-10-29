from extensions import db
from datetime import datetime

class SensorReading(db.Model):
    id = db.Column(db.BigInteger, primary_key=True)
    sensor_id = db.Column(db.Integer, db.ForeignKey("sensor.id"), index=True, nullable=False)
    ts = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    value = db.Column(db.Float, nullable=False)

    __table_args__ = (db.Index("idx_sensor_ts", "sensor_id", "ts"),)
