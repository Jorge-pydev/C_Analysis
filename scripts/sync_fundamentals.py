import os
import json
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.models.fundamentals import Fundamentals
from app.models.company import Company

# Construir ruta absoluta al directorio raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

INPUT_JSON = os.path.join(DATA_DIR, "fundamentals_dow30.json")


def load_json():
    with open(INPUT_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def sync_fundamentals(db: Session, data: dict):
    for symbol, metrics in data.items():
        print(f"Procesando {symbol}...")

        # Buscar company_id a partir del símbolo
        company = db.query(Company).filter(Company.symbol == symbol).first()

        if not company:
            print(f"⚠ No existe company para {symbol}, saltando...")
            continue

        company_id = company.id

        # Buscar si ya existen fundamentales para esa empresa
        existing = (
            db.query(Fundamentals)
            .filter(Fundamentals.company_id == company_id)
            .first()
        )

        if existing:
            # Actualizar campos
            for key, value in metrics.items():
                if hasattr(existing, key):
                    setattr(existing, key, value)
        else:
            # Crear nuevo registro
            new_entry = Fundamentals(
                company_id=company_id,
                **{k: v for k, v in metrics.items() if hasattr(Fundamentals, k)}
            )
            db.add(new_entry)

    db.commit()
    print("\n🎉 Sincronización completada correctamente.")


def main():
    data = load_json()
    db = SessionLocal()

    try:
        sync_fundamentals(db, data)
    finally:
        db.close()


if __name__ == "__main__":
    main()

