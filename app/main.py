from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.middleware.user_context import UserContextMiddleware

# Importar routers desde __init__.py
from app.routers import (
    home_router,
    auth_router,
    user_router,
    companies_router,
    guide_router,
    admin_router,
    watchlist_router,
    company_analysis_router,
    compare_router
)

print("MAIN FILE LOADED FROM:", __file__)

app = FastAPI()
app.add_middleware(UserContextMiddleware)

# Registrar routers en orden lógico
app.include_router(home_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(companies_router)
app.include_router(guide_router)
app.include_router(watchlist_router)
app.include_router(admin_router)
app.include_router(company_analysis_router)
app.include_router(compare_router)

# Archivos estáticos
app.mount("/static", StaticFiles(directory="app/static"), name="static")

if __name__ == "__main__":
    pass
