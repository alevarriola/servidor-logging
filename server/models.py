from sqlalchemy import Column, Integer, String, DateTime, func
from .database import Base

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False)        # Momento en que ocurrió el evento
    service = Column(String, nullable=False)            # Nombre del servicio (auth, payment, etc.)
    severity = Column(String, nullable=False)           # INFO, DEBUG, ERROR, etc.
    message = Column(String, nullable=False)            # Descripción
    received_at = Column(DateTime, server_default=func.now())  # Momento en que se guardó
