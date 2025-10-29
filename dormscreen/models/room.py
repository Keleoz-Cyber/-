from extensions import db

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    building_id = db.Column(db.Integer, db.ForeignKey("building.id"), nullable=False)
    name = db.Column(db.String(32), nullable=False)  # 302
    floor = db.Column(db.Integer)
    sensors = db.relationship("Sensor", backref="room", cascade="all,delete")
