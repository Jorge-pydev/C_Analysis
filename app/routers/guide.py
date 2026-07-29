from fastapi import APIRouter, Request
from app.core.templates import render

router = APIRouter()

@router.get("/guide")
def guia(request: Request):
    return render(
        "guide.html", request
    )
