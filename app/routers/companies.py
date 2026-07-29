from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.core.templates import render
from app.database.connection import get_db
from app.models import Index
from app.models.watchlist import Watchlist
router = APIRouter(prefix="/companies", tags=["Companies"])


# Función para formatear números grandes a T,B,M
def format_number(value):
    if value is None:
        return None

    if value >= 1_000_000_000_000:
        return f"{value / 1_000_000_000_000:.2f} T"
    elif value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.2f} B"
    elif value >= 1_000_000:
        return f"{value / 1_000_000:.2f} M"
    else:
        return str(value)


def sort_by_market_cap(company):
    return company["market_cap_raw"]

#Listado de compañías y datos

@router.get("/")
def companies(request: Request, index_id: int = None, db: Session = Depends(get_db)):

    indices = db.query(Index).all()

    if not index_id:
        index_id = indices[0].id if indices else None

    index_obj = db.query(Index).filter(Index.id == index_id).first() if index_id else None

    if not index_obj:
        return render(
            "companies.html",
            request,
            {
                "companies": [],
                "selected_index": None,
                "indices": indices
            }
        )

    user = request.state.user
    companies_data = []

    for ic in index_obj.companies:
        company = ic.company
        fundamentals = company.fundamentals

        market_cap_raw = fundamentals.market_cap if fundamentals else 0

        # Detectar si está en watchlist
        in_watchlist = False
        if user:
            in_watchlist = (
                db.query(Watchlist)
                .filter_by(user_id=user.id, company_id=company.id)
                .first()
                is not None
            )

        companies_data.append({
            "id": company.id,
            "logo_url": company.logo,
            "ticker": company.symbol,
            "name": company.name,
            "sector": company.sector,
            "industry": company.industry,
            "country": company.country,
            "exchange": company.exchange,
            "market_cap_raw": market_cap_raw,
            "market_cap": format_number(market_cap_raw),
            "revenue": format_number(fundamentals.revenue),
            "in_watchlist": in_watchlist
        })

    companies_data.sort(key=sort_by_market_cap, reverse=True)

    return render(
        "companies.html",
        request,
        {
            "companies": companies_data,
            "selected_index": index_id,
            "indices": indices,
            "current_user": user
        }
    )

