from app import app
from extensions import db
from models.alert import AlertRule

def add_rule(sensor_type, op, low=None, high=None, duration=0, enabled=True):
    """新增规则（若不存在则创建）"""
    exist = AlertRule.query.filter_by(sensor_type=sensor_type, op=op).first()
    if exist:
        print(f"✅ 已存在规则：{sensor_type} {op} {low or ''} {high or ''}")
        return
    rule = AlertRule(
        sensor_type=sensor_type,
        op=op,
        threshold_low=low,
        threshold_high=high,
        duration_sec=duration,
        enabled=enabled
    )
    db.session.add(rule)
    db.session.commit()
    print(f"✅ 新建规则：{sensor_type} {op} {low or ''} {high or ''} （id={rule.id}）")

with app.app_context():
    print("📘 初始化预警规则中...")
    add_rule("co2", ">", low=1000, duration=0)      # CO₂ > 1000 ppm
    add_rule("temp", ">", low=30, duration=0)       # 温度 > 30℃
    add_rule("humi", "<", low=30, duration=0)       # 湿度 < 30%
    print("🎉 规则初始化完成！")
