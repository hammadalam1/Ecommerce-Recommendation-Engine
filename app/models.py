from pydantic import BaseModel, Field
from typing import Optional, List


class Product(BaseModel):
    product_id: int
    product_name: str
    category: str
    price: float
    rating: float
    stock: int
    description: str


class ProductResponse(Product):
    score: Optional[float] = None


class RecommendationRequest(BaseModel):
    category: str
    budget: float = Field(gt=0)
    top_n: int = Field(gt=0)


class HealthResponse(BaseModel):
    status: str