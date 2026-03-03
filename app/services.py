from typing import List, Optional
from app.models import Product, ProductResponse


class ProductService:
    def __init__(self, products: List[Product]):
        self.products = products

    def filter_products(
        self,
        category: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        min_rating: Optional[float] = None,
    ) -> List[Product]:

        filtered = self.products

        if category:
            filtered = [p for p in filtered if p.category.lower() == category.lower()]

        if min_price is not None:
            filtered = [p for p in filtered if p.price >= min_price]

        if max_price is not None:
            filtered = [p for p in filtered if p.price <= max_price]

        if min_rating is not None:
            filtered = [p for p in filtered if p.rating >= min_rating]

        return filtered

    def recommend_products(
        self, category: str, budget: float, top_n: int
    ) -> List[ProductResponse]:

        filtered = [
            p for p in self.products
            if p.category.lower() == category.lower() and p.price <= budget
        ]

        if not filtered:
            return []

        scored_products = []

        for p in filtered:
            score = (p.rating * 2) + (1 if p.stock > 0 else -1)

            scored_products.append(
                ProductResponse(**p.dict(), score=score)
            )

        scored_products.sort(key=lambda x: x.score, reverse=True)

        return scored_products[:top_n]