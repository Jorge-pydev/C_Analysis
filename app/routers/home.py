from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.company import Company
from app.core.templates import render

router = APIRouter(tags=["Home"])

@router.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    companies = db.query(Company).limit(8).all()
    return render(
        "home.html",
        request,
        {
            "companies": companies,
        }
    )