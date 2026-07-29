from pydantic import BaseModel, ConfigDict


class IndexCompanyBase(BaseModel):
    index_id: int
    company_id: int

class IndexCompanyRead(IndexCompanyBase):
    id: int

    model_config = ConfigDict(from_attributes=True)