import json
from app.database.connection import SessionLocal
from app.services.company_service import (
    get_company_by_symbol,
    create_company
)
from app.models.index_company import IndexCompany
from app.models.index import Index
from scripts.sync_fundamentals import sync_fundamentals, load_json

#Funciones para obtener los datos de los json originales
def sync_index_from_json(index_name: str, json_path: str):
    db = SessionLocal()

    index = db.query(Index).filter_by(name=index_name).first()
    if not index:
        raise Exception(f"El índice '{index_name}' no existe.")

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # data es una LISTA de perfiles
    for profile in data:
        symbol = profile["symbol"]

        company = get_company_by_symbol(db, symbol)

        if not company:
            # Crear empresa con todos los datos del JSON
            company = create_company(db, {
                "symbol": symbol,
                "name": profile.get("name"),
                "sector": profile.get("sector"),
                "industry": profile.get("industry"),
                "country": profile.get("country"),
                "exchange": profile.get("exchange"),
                "logo": profile.get("logo")
            })
        else:
            # Actualizar empresa existente
            company.name = profile.get("name", company.name)
            company.sector = profile.get("sector", company.sector)
            company.industry = profile.get("industry", company.industry)
            company.country = profile.get("country", company.country)
            company.exchange = profile.get("exchange", company.exchange)
            company.logo = profile.get("logo", company.logo)

            db.add(company)
            db.commit()

        # Crear relación index-company si no existe
        exists = db.query(IndexCompany).filter_by(
            index_id=index.id,
            company_id=company.id
        ).first()

        if not exists:
            db.add(IndexCompany(index_id=index.id, company_id=company.id))

    db.commit()
    db.close()

    print(f"[SYNC] Índice '{index_name}' sincronizado desde JSON.")


def sync_all(index_name: str, companies_json: str, fundamentals_json: str):
    print(f"[SYNC] Iniciando sincronización completa para {index_name}")

    # Sincronizar compañías + logos + relaciones
    sync_index_from_json(index_name, companies_json)

    # Sincronizar fundamentales
    data = load_json()  # carga fundamentals_json
    db = SessionLocal()
    try:
        sync_fundamentals(db, data)
    finally:
        db.close()

    print(f"[SYNC] Sincronización completa para {index_name}")


