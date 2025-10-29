from extensions import db

class Sensor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"), nullable=False, index=True)
    type = db.Column(db.String(16), index=True)   # temp/humi/co2/pm25/power
    sn = db.Column(db.String(64), unique=True, index=True)  # 设备序列号
    unit = db.Column(db.String(8))
    online = db.Column(db.Boolean, default=True)
