"""Тесты загрузки категорий и товаров из JSON."""

from pathlib import Path

from src.category import Category
from src.product import Product
from src.utils import create_objects_from_json


def test_create_objects_from_json_returns_categories(products_json_path: Path) -> None:
    """Функция создаёт объекты Category с объектами Product внутри."""
    categories = create_objects_from_json(products_json_path)

    assert len(categories) == 2
    assert all(isinstance(category, Category) for category in categories)

    first = categories[0]
    assert first.name == "Смартфоны"
    assert first.description == "Мобильные устройства"

    internal_products = first._Category__products
    assert len(internal_products) == 2
    assert all(isinstance(product, Product) for product in internal_products)

    product = internal_products[0]
    assert product.name == "Iphone 15"
    assert product.description == "512GB, Gray space"
    assert product.price == 210000.0
    assert product.quantity == 8


def test_create_objects_from_json_products_string(products_json_path: Path) -> None:
    """Геттер products отдаёт строку по шаблону для всех товаров категории."""
    categories = create_objects_from_json(products_json_path)

    expected = "Iphone 15, 210000 руб. Остаток: 8 шт.\n" "Xiaomi Redmi Note 11, 31000 руб. Остаток: 14 шт.\n"
    assert categories[0].products == expected


def test_create_objects_from_json_updates_counters(products_json_path: Path) -> None:
    """Счётчики Category заполняются по данным из JSON."""
    create_objects_from_json(products_json_path)

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_create_objects_from_json_with_empty_list(empty_json_path: Path) -> None:
    """Пустой JSON даёт пустой список категорий."""
    assert create_objects_from_json(empty_json_path) == []


def test_create_objects_from_json_reads_project_file() -> None:
    """Реальный data/products.json из репозитория загружается корректно."""
    categories = create_objects_from_json(Path("data") / "products.json")

    assert len(categories) == 2
    assert categories[0].name == "Смартфоны"
    assert len(categories[0]._Category__products) == 3
    assert categories[1].name == "Телевизоры"
    assert len(categories[1]._Category__products) == 1
