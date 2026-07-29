from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.connection import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    sector = Column(String, nullable=True)
    industry = Column(String, nullable=True)
    country = Column(String, nullable=True)
    exchange = Column(String, nullable=True)
    logo = Column(String, nullable=True)

    fundamentals = relationship("Fundamentals", back_populates="company", uselist=False)
    indices = relationship("IndexCompany", back_populates="company")
    watchlist = relationship("Watchlist", back_populates="company")
    analysis = relationship("Analysis", uselist=False, back_populates="company")
