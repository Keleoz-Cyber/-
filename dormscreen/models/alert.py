from extensions import db

class AlertRule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sensor_type = db.Column(db.String(16), nullable=False)  # co2/temp/...
    op = db.Column(db.String(8), default=">")                # >, <, between
    threshold_low = db.Column(db.Float)
    threshold_high = db.Column(db.Float)
    duration_sec = db.Column(db.Integer, default=0)
    enabled = db.Column(db.Boolean, default=True)

class AlertEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"))
    sensor_id = db.Column(db.Integer, db.ForeignKey("sensor.id"))
    sensor_type = db.Column(db.String(16))
    start_ts = db.Column(db.DateTime)
    end_ts = db.Column(db.DateTime, nullable=True)
    severity = db.Column(db.String(8), default="warn")      # info/warn/crit
    msg = db.Column(db.String(255))
    status = db.Column(db.String(8), default="open")        # open/closed/acked
