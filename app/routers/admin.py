from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from app.core.templates import render
from app.database.connection import get_db
from app.models.user import User
from app.models.index import Index
from app.utils.admin_required import require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])



# PANEL PRINCIPAL

@router.get("/")
def admin_home(request: Request, db: Session = Depends(get_db)):
    require_admin(request)

    users = db.query(User).all()
    indices = db.query(Index).all()

    return render(
        "admin/admin_home.html",
        request,
        {
            "users": users,
            "indices": indices,
        }
    )



# GESTIÓN DE USUARIOS

@router.post("/users/toggle_admin/{user_id}")
def toggle_admin(request: Request, user_id: int, db: Session = Depends(get_db)):
    require_admin(request)

    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.is_admin = not user.is_admin
        db.commit()

    return render(
        "admin/redirect.html",
        request,
        {"url": "/admin"}
    )


@router.post("/users/delete/{user_id}")
def delete_user(request: Request, user_id: int, db: Session = Depends(get_db)):
    require_admin(request)

    user = db.query(User).filter(User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()

    return render(
        "admin/redirect.html",
        request,
        {"url": "/admin"}
    )



# ACTUALIZAR ÍNDICE (BETA)

@router.post("/update-index/{index_id}")
def update_index(request: Request, index_id: int, db: Session = Depends(get_db)):
    require_admin(request)

    # Placeholder BETA
    print(f"[BETA] Actualizando índice {index_id} con YahooQuery...")

    return render(
        "admin/redirect.html",
        request,
        {"url": "/admin"}
    )
