from flask import Response, request
from flask_login import login_required
from . import bp
from services.export import export_readings_csv

@bp.get("/export/readings.csv")
@login_required
def export_csv():
    room_id = request.args.get("room_id", type=int)
    metric = request.args.get("metric", "co2")
    start = request.args.get("start")
    end = request.args.get("end")
    csv_text = export_readings_csv(room_id, metric, start, end)
    return Response(
        csv_text, mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=readings.csv"}
    )
