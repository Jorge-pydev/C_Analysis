
from pydantic import BaseModel, ConfigDict
from typing import Optional

class FundamentalsBase(BaseModel):
    market_cap: Optional[float] = None
    revenue: Optional[float] = None
    dividend_yield: Optional[float] = None

    pe_ratio: Optional[float] = None
    pb_ratio: Optional[float] = None
    ps_ratio: Optional[float] = None

    roe: Optional[float] = None
    roa: Optional[float] = None
    profit_margin: Optional[float] = None
    operating_margin: Optional[float] = None
    gross_margin: Optional[float] = None
    ebitda_margin: Optional[float] = None

    quick_ratio: Optional[float] = None
    current_ratio: Optional[float] = None
    debt_to_equity: Optional[float] = None



class FundamentalsCreate(FundamentalsBase):
    company_id: int


class FundamentalsResponse(FundamentalsBase):
    id: int
    company_id: int

    model_config = ConfigDict(from_attributes=True)

