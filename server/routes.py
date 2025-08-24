from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from datetime import datetime
from .models import Log
from .config import VALID_TOKENS
from .database import get_db

# Creamos un Blueprint para organizar rutas
bp = Blueprint("logs", __name__)

# Helper para validar token
def validate_token(auth_header):
    if not auth_header or not auth_header.startswith("Token "):
        return None
    token = auth_header.split(" ")[1]
    return VALID_TOKENS.get(token)

# Endpoint POST /logs
@bp.route("/logs", methods=["POST"])
def post_logs():
    auth_header = request.headers.get("Authorization")
    service_name = validate_token(auth_header)

    if not service_name:
        return jsonify({"error": "Quién sos, bro?"}), 401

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
        if not all(k in log for k in ("timestamp", "service", "severity", "message")):
            continue  # ignoramos logs inválidos
        try:
            timestamp = datetime.fromisoformat(log["timestamp"])
        except ValueError:
            continue  # ignoramos timestamps inválidos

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
