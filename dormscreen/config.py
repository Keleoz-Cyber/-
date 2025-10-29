import os
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY","dev-key")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:123456@localhost/dorm_env"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
