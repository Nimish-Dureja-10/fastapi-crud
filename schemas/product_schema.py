from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    id: int
    name: str
    description: str
    price: int
    quantity: int

class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes= True


class ProductUpdate(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None
    quantity: Optional[int] = None


class ProductUpdateResponse(ProductUpdate):
    id: int
    name: str
    description: str
    price: int
    quantity: int

    class Config:
        from_attributes = True