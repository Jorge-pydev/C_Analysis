from pydantic import BaseModel, ConfigDict


class CompanyBase(BaseModel):
    symbol: str
    name: str
    sector: str | None = None
    industry: str | None = None
    country: str | None = None
    exchange: str | None = None
    logo: str | None = None

class CompanyRead(CompanyBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
