from app.database.connection import engine, Base
from app.models.user import User
from app.models.company import Company
from app.models.index import Index
from app.models.index_company import IndexCompany
from app.models.watchlist import Watchlist
from app.models.fundamentals import Fundamentals
from app.models.analysis import Analysis

#Script para crear las tablas en la base de datos

print("Creando tablas...")
Base.metadata.create_all(bind=engine)
print("Tablas creadas.")





