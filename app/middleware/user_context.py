from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from jose import jwt, JWTError
from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import SECRET_KEY, ALGORITHM

#contexto de usuario para el comportamiento de la plataforma
class UserContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request.state.user = None

        token = request.cookies.get("access_token")

        if token:
            try:
                payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
                username = payload.get("sub")

                if username:
                    db = SessionLocal()
                    try:
                        user = db.query(User).filter(User.username == username).first()
                        request.state.user = user
                        print(user.is_admin)
                    finally:
                        db.close()


            except JWTError:
                pass

        response = await call_next(request)
        return response