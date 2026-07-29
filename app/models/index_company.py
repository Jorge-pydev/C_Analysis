from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

from app.database.connection import Base

class IndexCompany(Base):
    __tablename__ = "index_companies"

    id = Column(Integer, primary_key=True, index=True)
    index_id = Column(Integer, ForeignKey("indices.id"), nullable=False)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)

    index = relationship("Index", back_populates="companies")
    company = relationship("Company", back_populates="indices")