import requests
from datetime import datetime
import random
import time

# URL de tu servidor
SERVER_URL = "http://127.0.0.1:5000/logs"

# Token válido para este servicio
TOKEN = "TOKEN789"

# Nombre del servicio
SERVICE_NAME = "random-service"

# Severities posibles
SEVERITIES = ["INFO", "ERROR", "WARNING"]

# Mensajes random
MESSAGES = [
    "Simulación iniciada",
    "Evento inesperado detectado",
    "Bug encontrado en módulo experimental",
    "Proceso finalizado con advertencias",
    "Datos aleatorios generados correctamente",
]

def generate_log():
    '''Genera un log random'''
    log = {
        "timestamp": datetime.utcnow().isoformat(),
        "service": SERVICE_NAME,
        "severity": random.choice(SEVERITIES),
        "message": random.choice(MESSAGES)
    }
    return log

def send_log(log):
    '''Envía un log al servidor'''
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
