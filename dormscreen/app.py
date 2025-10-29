from flask import Flask
from config import Config
from extensions import db, migrate, login_manager
from models import register_models
from blueprints.auth import bp as auth_bp
from blueprints.admin import bp as admin_bp
from blueprints.dashboard import bp as dash_bp
from blueprints.ingest import bp as ingest_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    register_models()  # 注册模型，避免循环导入

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(dash_bp, url_prefix="/")
    app.register_blueprint(ingest_bp, url_prefix="/api")
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
