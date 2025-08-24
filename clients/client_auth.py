import requests
from datetime import datetime
import random
import time

# URL de tu servidor
SERVER_URL = "http://127.0.0.1:5000/logs"

# Token válido para este servicio
TOKEN = "TOKEN123"

# Nombre del servicio
SERVICE_NAME = "auth-service"

# Severities posibles
SEVERITIES = ["INFO", "DEBUG", "ERROR", "WARNING"]

# Mensajes random
MESSAGES = [
    "Usuario logueado correctamente",
    "Usuario no encontrado",
    "Contraseña incorrecta",
    "Timeout en la base de datos",
    "Token expirado",
    "Error interno del servidor"
]

def generate_log():
    """Genera un log random"""
    log = {
        "timestamp": datetime.utcnow().isoformat(),
        "service": SERVICE_NAME,
        "severity": random.choice(SEVERITIES),
        "message": random.choice(MESSAGES)
    }
    return log

def send_log(log):
    """Envía un log al servidor"""
    headers = {
        "Authorization": f"Token {TOKEN}",
        "Content-Type": "application/json"
    }
    response = requests.post(SERVER_URL, json=log, headers=headers)
    return response

if __name__ == "__main__":
    # Enviamos 5 logs como prueba
    for _ in range(5):
        log = generate_log()
        response = send_log(log)
        print(f"Enviado log: {log}")
        print(f"Respuesta servidor: {response.status_code} {response.json()}")
        time.sleep(1)  # espera 1 segundo entre logs
