from pydantic import BaseModel, ConfigDict


class IndexBase(BaseModel):
    name: str
    symbol: str

class IndexRead(IndexBase):
    id: int

    model_config = ConfigDict(from_attributes=True)