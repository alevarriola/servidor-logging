from flask import Flask
from .database import engine, Base
from .routes import bp as logs_bp

def create_app():
    app = Flask(__name__)

    # Crear las tablas si no existen
    Base.metadata.create_all(bind=engine)

    # Registrar rutas
    app.register_blueprint(logs_bp)

    # Ruta simple de prueba
    @app.route("/")
    def index():
        return {"message": "Servidor de Logging funcionando!"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
