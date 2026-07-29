from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database.connection import Base

class Fundamentals(Base):
    __tablename__ = "fundamentals"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)

    # Metricas financieras
    market_cap = Column(Float, nullable=True)
    revenue = Column(Float, nullable=True)
    dividend_yield = Column(Float, nullable=True)

    # Ratios de valoración
    pe_ratio = Column(Float, nullable=True)
    pb_ratio = Column(Float, nullable=True)
    ps_ratio = Column(Float, nullable=True)

    # Rentabilidad
    roe = Column(Float, nullable=True)
    roa = Column(Float, nullable=True)
    profit_margin = Column(Float, nullable=True)
    operating_margin = Column(Float, nullable=True)
    gross_margin = Column(Float, nullable=True)
    ebitda_margin = Column(Float, nullable=True)

    # Liquidez y riesgo
    quick_ratio = Column(Float, nullable=True)
    current_ratio = Column(Float, nullable=True)
    debt_to_equity = Column(Float, nullable=True)


    company = relationship("Company", back_populates="fundamentals")

