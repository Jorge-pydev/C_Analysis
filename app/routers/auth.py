from fastapi import APIRouter, Depends, Request, Form
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

from app.database.connection import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token
from app.core.templates import render   # ← IMPORTANTE

router = APIRouter(prefix="/auth", tags=["Auth"])



# Rutas HTML

@router.get("/login")
def login_page(request: Request):
    return render("login.html", request)


@router.get("/register")
def register_page(request: Request):
    return render("register.html", request)



# Registro (POST)

@router.post("/register")
def register_user(
    request: Request,
    email: str = Form(...),
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    if db.query(User).filter(User.email == email).first():
        return render(
            "register.html",
            request,
            {"error": "El email ya está registrado"},
        )

    if db.query(User).filter(User.username == username).first():
        return render(
            "register.html",
            request,
            {"error": "El nombre de usuario ya existe"},
        )

    hashed = hash_password(password)

    new_user = User(
        email=email,
        username=username,
        hashed_password=hashed
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return render(
        "login.html",
        request,
        {"msg": "Cuenta creada correctamente. Inicia sesión."}
    )



# Login (POST)

@router.post("/login")
def login(
    request: Request,
    identifier: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    db_user = (
        db.query(User)
        .filter(
            (User.email == identifier) |
            (User.username == identifier)
        )
        .first()
    )

    if not db_user or not verify_password(password, db_user.hashed_password):
        return render(
            "login.html",
            request,
            {"error": "Credenciales inválidas"},
        )

    token = create_access_token(
        username=db_user.username,
        email=db_user.email
    )

    redirect_url = "/admin" if db_user.is_admin else "/"
    response = RedirectResponse(url=redirect_url, status_code=302)

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=3600
    )

    return response

# Logout (Get)

@router.get("/logout")
def logout():
    response = RedirectResponse(url="/")
    response.delete_cookie("access_token")
    return response