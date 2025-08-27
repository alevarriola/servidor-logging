from datetime import datetime
from .config import VALID_TOKENS

def validate_token(auth_header: str):
    '''Valida el token de Authorization header y devuelve el nombre del servicio'''
    if not auth_header or not auth_header.startswith("Token "):
        return None
    token = auth_header.split(" ")[1]
    return VALID_TOKENS.get(token)

def parse_date(date_str: str):
    '''Intenta parsear un string ISO8601 a datetime. Devuelve None si falla'''
    try:
        return datetime.fromisoformat(date_str)
    except (TypeError, ValueError):
        return None

def log_to_dict(log):
    '''Convierte un objeto Log en un dict serializable a JSON'''
    return {
        "timestamp": log.timestamp.isoformat(),
        "service": log.service,
        "severity": log.severity,
        "message": log.message,
        "received_at": log.received_at.isoformat()
    }
