import csv
from typing import List
from app.models import Product


class DataLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.products: List[Product] = []

    def load_data(self) -> List[Product]:
        try:
            with open(self.file_path, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.products = [
                    Product(
                        product_id=int(row["product_id"]),
                        product_name=row["product_name"],
                        category=row["category"],
                        price=float(row["price"]),
                        rating=float(row["rating"]),
                        stock=int(row["stock"]),
                        description=row["description"],
                    )
                    for row in reader
                ]
            return self.products
        except Exception as e:
            raise RuntimeError(f"Error loading data: {e}")