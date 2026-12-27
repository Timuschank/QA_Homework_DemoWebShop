from dataclasses import dataclass


@dataclass
class Product:
    name: str
    category: str = "Books"
    quantity: int = 1
