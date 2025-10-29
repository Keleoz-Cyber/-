from extensions import db, login_manager

def register_models():
    from .user import User          # noqa
    from .building import Building  # noqa
    from .room import Room          # noqa
    from .sensor import Sensor      # noqa
    from .reading import SensorReading  # noqa
    from .alert import AlertRule, AlertEvent  # noqa

@login_manager.user_loader
def load_user(user_id):
    from .user import User
    try:
        return User.query.get(int(user_id))
    except Exception:
        return None
