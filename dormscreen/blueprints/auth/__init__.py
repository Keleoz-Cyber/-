from flask import Blueprint
bp = Blueprint("auth", __name__, template_folder="../../templates")

# 这一行很关键！导入 views 才会注册路由
from . import views  # noqa
