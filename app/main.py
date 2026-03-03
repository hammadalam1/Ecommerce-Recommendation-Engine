from fastapi import FastAPI, Query, HTTPException
from typing import List, Optional
import os
from fastapi import FastAPI
from app.data_loader import DataLoader
from app.models import (
    Product,
    ProductResponse,
    RecommendationRequest,
    HealthResponse,
)
from app.services import ProductService


app = FastAPI(title="Product Recommendation API")


# Dynamically build correct path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "tests", "products.csv")

data_loader = DataLoader(file_path)
products = data_loader.load_data()
product_service = ProductService(products)





# # Load data on startup
# data_loader = DataLoader("products.csv")
# products = data_loader.load_data()
# product_service = ProductService(products)


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/products", response_model=List[Product])
def get_products(
    category: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    min_rating: Optional[float] = Query(None, ge=0, le=5),
) -> List[Product]:

    if min_price and max_price and min_price > max_price:
        raise HTTPException(status_code=400, detail="min_price cannot be greater than max_price")

    return product_service.filter_products(
        category=category,
        min_price=min_price,
        max_price=max_price,
        min_rating=min_rating,
    )


@app.post("/recommend", response_model=List[ProductResponse])
def recommend_products(request: RecommendationRequest) -> List[ProductResponse]:

    recommendations = product_service.recommend_products(
        category=request.category,
        budget=request.budget,
        top_n=request.top_n,
    )

    if not recommendations:
        raise HTTPException(status_code=404, detail="No products found")

    return recommendations