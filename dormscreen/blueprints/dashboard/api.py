from flask import jsonify, request
from . import bp
from services.metrics import overview_kpi, top_rooms, timeseries_data, open_alerts

@bp.get("/api/overview")
def api_overview():
    building_id = request.args.get("building_id", type=int)
    return jsonify(overview_kpi(building_id))

@bp.get("/api/top")
def api_top():
    metric = request.args.get("metric", "co2")
    limit = request.args.get("limit", 10, type=int)
    return jsonify(top_rooms(metric, limit))

@bp.get("/api/timeseries")
def api_ts():
    room_id = request.args.get("room_id", type=int)
    metric = request.args.get("metric", "co2")
    hours = request.args.get("hours", 24, type=int)
    step = request.args.get("step", "10m")
    return jsonify(timeseries_data(room_id, metric, hours, step))

@bp.get("/api/alerts")
def api_alerts():
    return jsonify(open_alerts())
