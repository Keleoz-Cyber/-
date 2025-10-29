from app import app
from extensions import db
from models.user import User

with app.app_context():
    u = User.query.filter_by(username="admin").first()
    if not u:
        u = User(username="admin", role="admin")
        u.set_password("123456")
        db.session.add(u); db.session.commit()
        print("created admin / 123456")
    else:
        print("admin already exists")
