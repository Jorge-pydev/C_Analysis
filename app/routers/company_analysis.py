from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.company import Company
from app.models.analysis import Analysis
from app.models.fundamentals import Fundamentals
from app.core.templates import render
from app.services.analysis_text import generate_analysis_text

router = APIRouter(prefix="/company", tags=["Company View"])


@router.get("/{company_id}")
def company_view(company_id: int, request: Request, db: Session = Depends(get_db)):
    """
    Renderiza la página HTML con el análisis completo de una empresa.
    """

    # Empresa
    company = db.query(Company).filter(Company.id == company_id).first()
    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")

    # Análisis (sector + índice)
    analysis = db.query(Analysis).filter(Analysis.company_id == company_id).first()
    if analysis is None:
        raise HTTPException(status_code=404, detail="Analysis not found")

    # Fundamentales de la empresa
    fundamentals = db.query(Fundamentals).filter(Fundamentals.company_id == company_id).first()
    if fundamentals is None:
        raise HTTPException(status_code=404, detail="Fundamentals not found")

    # Métricas comparables
    comparable_metrics = [
        "pe_ratio", "pb_ratio", "ps_ratio",
        "roe", "roa", "profit_margin",
        "operating_margin", "gross_margin", "ebitda_margin",
        "quick_ratio", "current_ratio", "debt_to_equity"
    ]

    # Métricas solo de empresa
    company_only_metrics = ["revenue", "market_cap"]

    # Diccionario base
    analysis_data = {
        "company_id": company.id,
        "symbol": company.symbol,
        "name": company.name,
        "sector": company.sector,
        "industry": company.industry,
        "country": company.country,
        "exchange": company.exchange,
        "logo": company.logo,

        # Nuevos scores
        "score_sector": analysis.score_sector,
        "score_index": analysis.score_index,
        "score_final": analysis.score_final,
    }

    # Añadir fundamentales de la empresa
    for m in comparable_metrics + company_only_metrics:
        analysis_data[m] = getattr(fundamentals, m)

    # Añadir promedios sectoriales e indexados
    for m in comparable_metrics:
        analysis_data[f"sector_{m}"] = getattr(analysis, f"sector_{m}")
        analysis_data[f"index_{m}"] = getattr(analysis, f"index_{m}")

    # Análisis contextual (texto explicativo)
    analysis_text = generate_analysis_text(company, analysis_data)

    # Render
    return render(
        "company.html",
        request,
        {
            "company": company,
            "analysis": analysis_data,
            "analysis_text": analysis_text,
        }
    )