from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session, selectinload

from app.database.connection import get_db
from app.core.deps import get_current_user
from app.core.templates import render

from app.models.company import Company
from app.services.company_service import (
    get_company_by_symbol,
    add_to_watchlist,
    get_user_watchlist,
    remove_from_watchlist
)
from app.schemas.company import CompanyRead


router = APIRouter(prefix="/watchlist", tags=["Watchlist"])

# Funciones de la watchlist (CRUD)

@router.post("/{symbol}")
def add_company_to_watchlist(
    symbol: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    company = get_company_by_symbol(db, symbol)

    if not company:
        raise HTTPException(status_code=404, detail="Company not found in DB (FMP sync pending)")

    entry = add_to_watchlist(db, user.id, company.id)

    if entry is None:
        raise HTTPException(status_code=400, detail="Company already in watchlist")

    return {"message": f"{symbol} added to watchlist"}


@router.get("/", response_model=list[CompanyRead])
def get_watchlist(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    entries = get_user_watchlist(db, user.id)
    company_ids = [e.company_id for e in entries]

    companies = (
        db.query(Company)
        .options(selectinload(Company.fundamentals))
        .filter(Company.id.in_(company_ids))
        .all()
    )

    return companies


@router.delete("/{symbol}")
def remove_company_from_watchlist(
    symbol: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    company = get_company_by_symbol(db, symbol)

    if not company:
        raise HTTPException(status_code=404, detail="Company not found")

    removed = remove_from_watchlist(db, user.id, company.id)

    if not removed:
        raise HTTPException(status_code=400, detail="Company not in watchlist")

    return {"message": f"{symbol} removed from watchlist"}

# Ruta HTML

@router.get("/view")
def watchlist_page(
    request: Request,
    db: Session = Depends(get_db)
):
    user = request.state.user

    if not user:
        from fastapi.responses import RedirectResponse
        return RedirectResponse("/auth/login")

    entries = get_user_watchlist(db, user.id)
    company_ids = [e.company_id for e in entries]

    companies = (
        db.query(Company)
        .options(selectinload(Company.fundamentals))
        .filter(Company.id.in_(company_ids))
        .all()
    )

    companies_data = [
        {
            "company": c,
            "fundamentals": c.fundamentals
        }
        for c in companies
    ]

    return render(
        "watchlist.html",
        request,
        {"companies_data": companies_data}
    )
