from sqlalchemy.orm import Session
from app.models.company import Company
from app.models.watchlist import Watchlist

#Funciones para la gestión de companies y Watchlist (sync_service)
def get_company_by_symbol(db: Session, symbol: str):
    return (
        db.query(Company)
        .filter(Company.symbol == symbol.upper())
        .first()
    )


def create_company(db: Session, data: dict):
    company = Company(**data)
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


def add_to_watchlist(db: Session, user_id: int, company_id: int):
    # Verificar si ya existe
    existing = (
        db.query(Watchlist)
        .filter(
            Watchlist.user_id == user_id,
            Watchlist.company_id == company_id
        )
        .first()
    )

    if existing:
        return None  # El router se encarga de lanzar el error

    entry = Watchlist(user_id=user_id, company_id=company_id)
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def get_user_watchlist(db: Session, user_id: int):
    return (
        db.query(Watchlist)
        .filter(Watchlist.user_id == user_id)
        .all()
    )


def remove_from_watchlist(db: Session, user_id: int, company_id: int):
    entry = (
        db.query(Watchlist)
        .filter(
            Watchlist.user_id == user_id,
            Watchlist.company_id == company_id
        )
        .first()
    )

    if not entry:
        return False

    db.delete(entry)
    db.commit()
    return True
