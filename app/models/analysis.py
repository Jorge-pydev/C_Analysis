from sqlalchemy import Column, Integer, Numeric, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.database.connection import Base


class Analysis(Base):
    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), unique=True, nullable=False)

    # Scores
    # score_individual (BD) -> score_sector
    score_sector = Column(Numeric(5, 2), nullable=True)

    # score_relative (BD) -> score_index
    score_index = Column(Numeric(5, 2), nullable=True)

    # score_final
    score_final = Column(Numeric(5, 2), nullable=True)

    # Promedios sectoriales
    sector_pe_ratio = Column(Numeric(10, 4))
    sector_pb_ratio = Column(Numeric(10, 4))
    sector_ps_ratio = Column(Numeric(10, 4))
    sector_roe = Column(Numeric(10, 4))
    sector_roa = Column(Numeric(10, 4))
    sector_profit_margin = Column(Numeric(10, 4))
    sector_operating_margin = Column(Numeric(10, 4))
    sector_gross_margin = Column(Numeric(10, 4))
    sector_ebitda_margin = Column(Numeric(10, 4))
    sector_quick_ratio = Column(Numeric(10, 4))
    sector_current_ratio = Column(Numeric(10, 4))
    sector_debt_to_equity = Column(Numeric(10, 4))

    # Promedios del índice
    index_pe_ratio = Column(Numeric(10, 4), nullable=True)
    index_pb_ratio = Column(Numeric(10, 4), nullable=True)
    index_ps_ratio = Column(Numeric(10, 4), nullable=True)
    index_roe = Column(Numeric(10, 4), nullable=True)
    index_roa = Column(Numeric(10, 4), nullable=True)
    index_profit_margin = Column(Numeric(10, 4), nullable=True)
    index_operating_margin = Column(Numeric(10, 4), nullable=True)
    index_gross_margin = Column(Numeric(10, 4), nullable=True)
    index_ebitda_margin = Column(Numeric(10, 4), nullable=True)
    index_quick_ratio = Column(Numeric(10, 4), nullable=True)
    index_current_ratio = Column(Numeric(10, 4), nullable=True)
    index_debt_to_equity = Column(Numeric(10, 4), nullable=True)

    # Trazabilidad
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relación con Company
    company = relationship("Company", back_populates="analysis")