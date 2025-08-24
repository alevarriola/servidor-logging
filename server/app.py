from flask import Flask
from .database import engine, Base

def create_app():
    app = Flask(__name__)

    # Crear las tablas en la base de datos (si no existen)
    Base.metadata.create_all(bind=engine)

    @app.route("/")
    def index():
        return {"message": "Servidor de Logging funcionando!"}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
