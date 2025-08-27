
# Servicio de Logging Distribuido

Este proyecto implementa un **sistema de logging distribuido** donde múltiples servicios simulados pueden enviar logs a un servidor central, el cual los guarda, valida y permite consultarlos mediante filtros.

---

## Objetivo

Habilidades y conceptos adquiridos durante el challenge:

- Creación de servicios simulados que generan y envían logs por HTTP.
- Desarrollo de un servidor central usando Flask y SQLAlchemy.
- Validación de autenticación mediante tokens.
- Persistencia de datos en base de datos SQLite.
- Creación de endpoints con filtros para consultar logs.
- Buenas prácticas en diseño de APIs y manejo de errores.

---

## Arquitectura

El proyecto se divide en los siguientes módulos:

- `/server/`: Servidor principal del logging. Contiene:  
  - `app.py`: Inicialización de Flask y registro de rutas.  
  - `routes.py`: Endpoints para recibir y consultar logs.  
  - `models.py`: Modelo Log para SQLAlchemy.  
  - `database.py`: Conexión y manejo de la base de datos.  
  - `utils.py`: Funciones auxiliares como validación de tokens y parseo de fechas.  
  - `config.py`: Tokens válidos.

- `/clients/`: Servicios simulados que generan y envían logs:  
  - `client_auth.py`: Simula un servicio de autenticación.  
  - `client_payment.py`: Simula un servicio de pagos.  
  - `client_random.py`: Simula logs aleatorios.
  - `client_false.py`: Simula cliente sin acceso.
- `/venv/`: Entorno virtual de Python (no se sube al repositorio).

---

## Cómo usar

1. Clonar el repositorio:

```bash
  git clone https://github.com/alevarriola/servidor-logging.git
  cd servidor-logging`
```
2. Crear y activar un entorno virtual:
```bash
  python -m venv venv
  venv\Scripts\activate # Windows
  source venv/bin/activate # Linux / macOS
```
3. Instalar dependencias:
```bash
  pip install -r requirements.txt
```
4. Ejecutar el servidor:
```bash
  python -m server.app
```
5. Ejecutar un cliente de prueba (por ejemplo, `client_auth`):
```bash
  python clients/client_auth.py
```

---

## Funcionalidades

- Recepción de logs vía POST `/logs` con token de autenticación.  
- Consulta de logs vía GET `/logs` con filtros:  
- Por servicio (`service`)  
- Por nivel de severidad (`severity`)  
- Por rango de fechas (`start` y `end`)  
- Validación de logs enviados (campos obligatorios y formato de fecha).  
- Guardado de logs en base de datos SQLite.  
- Manejo de errores con respuestas claras en JSON.  
- Soporte para envío de múltiples logs a la vez.  
- Tokens únicos para cada servicio para evitar logs anónimos.

---

## Requisitos
```bash
  Python 3.9 o superior
  SQLite3
  Requests
  Flask
  SQLAlchemy
```


---

## Autor

Alejandro A.  
Programador en constante formación.  

GitHub: @alevarriola

---

## Licencia

Este proyecto está bajo la Licencia MIT.  
Consultá el archivo LICENSE para más información.




