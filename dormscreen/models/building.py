from extensions import db

class Building(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    campus = db.Column(db.String(64))
    rooms = db.relationship("Room", backref="building", cascade="all,delete")
