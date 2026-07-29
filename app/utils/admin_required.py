from fastapi import HTTPException, Request, status

#Verificación de isadmin.
def require_admin(request: Request):
    user = getattr(request.state, "user", None)

    if not user or not user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acceso restringido a administradores"
        )