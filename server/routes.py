from .utils import validate_token, parse_date, log_to_dict
from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from datetime import datetime
from .models import Log
from .config import VALID_TOKENS
from .database import get_db

# Creamos un Blueprint para organizar rutas
bp = Blueprint("logs", __name__)

# Endpoint POST /logs
@bp.route("/logs", methods=["POST"])
def post_logs():
    auth_header = request.headers.get("Authorization")
    service_name = validate_token(auth_header)

    # validamos token
    if not service_name:
        return jsonify({"error": "Quién sos, bro?"}), 401

    # validamos Json
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON inválido"}), 400

    # Permitimos enviar un solo log o lista de logs
    logs_to_insert = data if isinstance(data, list) else [data]
    inserted_count = 0

    # Abrimos sesión de DB
    db: Session = next(get_db())
    for log in logs_to_insert:
        # Validamos keys necesarias
        if not all(key in log for key in ("timestamp", "service", "severity", "message")):
            continue  # ignoramos logs inválidos
        
        timestamp = parse_date(log["timestamp"])
        if not timestamp:
            continue

        new_log = Log(
            timestamp=timestamp,
            service=log["service"],
            severity=log["severity"],
            message=log["message"]
        )
        db.add(new_log)
        inserted_count += 1

    db.commit()

    return jsonify({"status": "ok", "inserted": inserted_count})

# Endpoint GET /logs
@bp.route("/logs", methods=["GET"])
def get_logs():
    # Validamos autorización
    auth_header = request.headers.get("Authorization")
    service_name = validate_token(auth_header)
    
    if not service_name:
        return jsonify({"error": "Quién sos, bro?"}), 401
    
    # Query params
    service = request.args.get("service")
    severity = request.args.get("severity")
    start = parse_date(request.args.get("start"))
    end = parse_date(request.args.get("end"))

    # Abrimos sesión de DB
    db: Session = next(get_db())
    query = db.query(Log)

    # Creamos la query inicial
    query = db.query(Log)

    # Aplicamos filtros si vienen
    if service:
        query = query.filter(Log.service == service)
    if severity:
        query = query.filter(Log.severity == severity)
    if start:
        query = query.filter(Log.timestamp >= start)
    if end:
        query = query.filter(Log.timestamp <= end)

    # Ordenamos por timestamp ascendente
    logs = query.order_by(Log.timestamp.asc()).all()

    # Devolvemos en JSON
    return jsonify([log_to_dict(log) for log in logs])

