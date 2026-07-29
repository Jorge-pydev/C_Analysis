from .auth import router as auth_router
from .admin import router as admin_router
from .companies import router as companies_router
from .guide import router as guide_router
from .home import router as home_router
from .user import router as user_router
from .watchlist import router as watchlist_router
from .company_analysis import router as company_analysis_router
from .compare import router as compare_router

__all__ = [
    "auth_router",
    "admin_router",
    "companies_router",
    "guide_router",
    "home_router",
    "user_router",
    "watchlist_router",
    "company_analysis_router",
    "compare_router"
]