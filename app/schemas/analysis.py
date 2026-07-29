from pydantic import BaseModel, ConfigDict
from typing import Optional


class CompanyAnalysis(BaseModel):
    company_id: int
    symbol: str
    sector: str
    industry: str

    # Nuevos scores
    score_sector: float
    score_index: float | None = None
    score_final: float

    analysis_text: str | None = None

    # Sector averages
    sector_pe_ratio: Optional[float] = None
    sector_pb_ratio: Optional[float] = None
    sector_ps_ratio: Optional[float] = None
    sector_roe: Optional[float] = None
    sector_roa: Optional[float] = None
    sector_profit_margin: Optional[float] = None
    sector_operating_margin: Optional[float] = None
    sector_gross_margin: Optional[float] = None
    sector_ebitda_margin: Optional[float] = None
    sector_quick_ratio: Optional[float] = None
    sector_current_ratio: Optional[float] = None
    sector_debt_to_equity: Optional[float] = None

    # Index averages
    index_pe_ratio: Optional[float] = None
    index_pb_ratio: Optional[float] = None
    index_ps_ratio: Optional[float] = None
    index_roe: Optional[float] = None
    index_roa: Optional[float] = None
    index_profit_margin: Optional[float] = None
    index_operating_margin: Optional[float] = None
    index_gross_margin: Optional[float] = None
    index_ebitda_margin: Optional[float] = None
    index_quick_ratio: Optional[float] = None
    index_current_ratio: Optional[float] = None
    index_debt_to_equity: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)