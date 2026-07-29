from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from app.core.templates import render
from app.database.connection import get_db
from app.models.index import Index
from app.models.company import Company
from app.models.index_company import IndexCompany
from app.models.fundamentals import Fundamentals
from app.models.analysis import Analysis
from app.services.compare_text import analyze_comparison

router = APIRouter()

# UTILIDADES DE COMPARACIÓN

def metric(a, b, better="higher"):
    va = a if a is not None else 0
    vb = b if b is not None else 0

    if better == "higher":
        winner = "A" if va > vb else ("B" if vb > va else "EMPATE")
    else:
        winner = "A" if va < vb else ("B" if vb < va else "EMPATE")

    return {"a": va, "b": vb, "winner": winner}


def block(metrics: dict):
    winsA = sum(1 for m in metrics.values() if m["winner"] == "A")
    winsB = sum(1 for m in metrics.values() if m["winner"] == "B")

    if winsA > winsB:
        return "A"
    elif winsB > winsA:
        return "B"
    else:
        return "EMPATE"


def load_score_final(db: Session, company_id: int):
    row = (
        db.query(Analysis)
        .filter(Analysis.company_id == company_id)
        .first()
    )
    return row.score_final if row else None


def compare_score_indice_sector(score_a, score_b):
    sa = score_a or 0
    sb = score_b or 0

    winner = "A" if sa > sb else ("B" if sb > sa else "EMPATE")

    return {
        "metrics": {
            "score_indice_sector": {"a": sa, "b": sb, "winner": winner}
        },
        "winner": winner
    }

# COMPARACIÓN COMPLETA

def compare_all(fA, fB, scoreA, scoreB):

    liquidez = {
        "current_ratio": metric(fA.current_ratio, fB.current_ratio, "higher"),
        "quick_ratio": metric(fA.quick_ratio, fB.quick_ratio, "higher"),
    }

    riesgo = {
        "debt_to_equity": metric(fA.debt_to_equity, fB.debt_to_equity, "lower"),
    }

    valoracion = {
        "pe_ratio": metric(fA.pe_ratio, fB.pe_ratio, "lower"),
        "pb_ratio": metric(fA.pb_ratio, fB.pb_ratio, "lower"),
        "ps_ratio": metric(fA.ps_ratio, fB.ps_ratio, "lower"),
    }

    rentabilidad = {
        "roe": metric(fA.roe, fB.roe, "higher"),
        "roa": metric(fA.roa, fB.roa, "higher"),
        "profit_margin": metric(fA.profit_margin, fB.profit_margin, "higher"),
        "operating_margin": metric(fA.operating_margin, fB.operating_margin, "higher"),
        "gross_margin": metric(fA.gross_margin, fB.gross_margin, "higher"),
        "ebitda_margin": metric(fA.ebitda_margin, fB.ebitda_margin, "higher"),
    }

    tamano = {
        "market_cap": metric(fA.market_cap, fB.market_cap, "higher"),
        "revenue": metric(fA.revenue, fB.revenue, "higher"),
    }

    score_indice_sector = compare_score_indice_sector(scoreA, scoreB)

    return {
        "liquidez": {"metrics": liquidez, "winner": block(liquidez)},
        "riesgo": {"metrics": riesgo, "winner": block(riesgo)},
        "valoracion": {"metrics": valoracion, "winner": block(valoracion)},
        "rentabilidad": {"metrics": rentabilidad, "winner": block(rentabilidad)},
        "tamano": {"metrics": tamano, "winner": block(tamano)},
        "score_indice_sector": score_indice_sector,
    }


# RUTA PRINCIPAL

@router.get("/comparador")
def comparador(
    request: Request,
    index_id: int | None = None,
    symbolA: str | None = None,
    symbolB: str | None = None,
    db: Session = Depends(get_db)
):

    indices = db.query(Index).all()
    companies = []
    comparison = None
    conclusions = None
    error = None

    if index_id:
        companies = (
            db.query(Company)
            .join(IndexCompany, IndexCompany.company_id == Company.id)
            .filter(IndexCompany.index_id == index_id)
            .all()
        )

    # Validación de parámetros
    if index_id and symbolA and symbolB:

        companyA = db.query(Company).filter(Company.symbol == symbolA).first()
        companyB = db.query(Company).filter(Company.symbol == symbolB).first()

        if not companyA or not companyB:
            error = "Alguna de las empresas seleccionadas no existe en la base de datos."
            return render("compare.html", request, {
                "indices": indices,
                "companies": companies,
                "index_id": index_id,
                "symbolA": symbolA,
                "symbolB": symbolB,
                "comparison": None,
                "conclusions": None,
                "error": error
            })

        fA = db.query(Fundamentals).filter(Fundamentals.company_id == companyA.id).first()
        fB = db.query(Fundamentals).filter(Fundamentals.company_id == companyB.id).first()

        if not fA or not fB:
            error = "Alguna de las empresas no tiene datos fundamentales disponibles."
            return render("compare.html", request, {
                "indices": indices,
                "companies": companies,
                "index_id": index_id,
                "symbolA": symbolA,
                "symbolB": symbolB,
                "comparison": None,
                "conclusions": None,
                "error": error
            })

        scoreA = load_score_final(db, companyA.id)
        scoreB = load_score_final(db, companyB.id)

        comparison = compare_all(fA, fB, scoreA, scoreB)
        conclusions = analyze_comparison(comparison, symbolA, symbolB)

    return render(
        "compare.html",
        request,
        {
            "indices": indices,
            "companies": companies,
            "index_id": index_id,
            "symbolA": symbolA,
            "symbolB": symbolB,
            "comparison": comparison,
            "conclusions": conclusions,
            "error": error,
        }
    )
