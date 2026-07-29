from pydantic import BaseModel, ConfigDict


class WatchlistBase(BaseModel):
    company_id: int

class WatchlistRead(BaseModel):
    id: int
    company_id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)
