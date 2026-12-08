"""Category entity of the e-commerce core."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.product import Product


def _format_price(price: float) -> str:
    """Отформатировать цену без лишнего хвоста ``.0`` у целых значений."""
    return str(int(price)) if float(price).is_integer() else str(price)


class Category:
    """Категория товаров интернет-магазина."""

    name: str
    description: str

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: list[Product],
    ) -> None:
        """Инициализировать категорию и обновить общие счётчики."""
        self.name = name
        self.description = description
        self.__products: list[Product] = list(products)

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product: Product) -> None:
        """Добавить товар в приватный список товаров категории."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Вернуть все товары категории одной строкой по заданному шаблону."""
        return "".join(
            f"{product.name}, {_format_price(product.price)} руб. Остаток: {product.quantity} шт.\n"
            for product in self.__products
        )
