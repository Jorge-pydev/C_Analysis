from pydantic import BaseModel, EmailStr, ConfigDict

# Base
class UserBase(BaseModel):
    email: EmailStr
    username: str

# Registro
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

# Login (email o username)
class UserLogin(BaseModel):
    identifier: str   # puede ser email o username
    password: str

# Respuesta
class UserRead(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_admin: bool

    model_config = ConfigDict(from_attributes=True)