
import os
from app.database.connection import SessionLocal
from app.models.index import Index
from app.services.sync_service import sync_index_from_json

INDEX_NAME = "Dow Jones Industrial Average"
INDEX_SYMBOL = "^DJI"

# Construir ruta absoluta al directorio raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

JSON_PATH = os.path.join(DATA_DIR, "dow30_profiles.json")

def ensure_index():
    db = SessionLocal()
    index = db.query(Index).filter_by(name=INDEX_NAME).first()

    if not index:
        index = Index(name=INDEX_NAME, symbol=INDEX_SYMBOL)
        db.add(index)
        db.commit()
        print(f"[INIT] Índice '{INDEX_NAME}' creado.")
    else:
        print(f"[INIT] Índice '{INDEX_NAME}' ya existe.")

    db.close()


if __name__ == "__main__":
    print("[SYNC] Iniciando sincronización del índice…")
    ensure_index()
    sync_index_from_json(INDEX_NAME, JSON_PATH)
    print("[SYNC] Proceso completado.")


