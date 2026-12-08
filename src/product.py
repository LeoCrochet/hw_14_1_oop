"""Product entity of the e-commerce core."""

from __future__ import annotations

from typing import Any


class Product:
    """Товар интернет-магазина."""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
    ) -> None:
        """Инициализировать товар с заданными характеристиками."""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, data: dict[str, Any], products: list[Product] | None = None) -> Product:
        """Создать товар из словаря, объединив его с уже существующим дубликатом.

        Если в ``products`` найден товар с тем же названием, количество
        суммируется, а цена берётся наибольшая. В этом случае возвращается
        уже существующий объект.
        """
        name = data["name"]

        if products is not None:
            for product in products:
                if product.name == name:
                    product.quantity += data["quantity"]
                    product.price = max(product.price, data["price"])
                    return product

        return cls(
            name=name,
            description=data["description"],
            price=data["price"],
            quantity=data["quantity"],
        )