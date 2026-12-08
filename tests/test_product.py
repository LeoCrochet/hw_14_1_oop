"""Тесты класса Product."""

import pytest

from src.product import Product


def test_product_init_sets_all_fields(product_one: Product) -> None:
    """Проверить, что все четыре поля сохранены при инициализации."""
    assert product_one.name == "Samsung Galaxy S23 Ultra"
    assert product_one.description == "256GB, Серый цвет, 200MP камера"
    assert product_one.price == 180000.0
    assert product_one.quantity == 5


def test_product_field_types(product_one: Product) -> None:
    """Цена должна быть float, количество — int."""
    assert isinstance(product_one.name, str)
    assert isinstance(product_one.description, str)
    assert isinstance(product_one.price, float)
    assert isinstance(product_one.quantity, int)


@pytest.mark.parametrize(
    ("name", "description", "price", "quantity"),
    [
        ("Iphone 15", "512GB, Gray space", 210000.0, 8),
        ("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14),
    ],
)
def test_product_init_with_different_values(
    name: str,
    description: str,
    price: float,
    quantity: int,
) -> None:
    """Инициализация корректно работает с разными наборами данных."""
    product = Product(name=name, description=description, price=price, quantity=quantity)

    assert product.name == name
    assert product.description == description
    assert product.price == price
    assert product.quantity == quantity


def test_product_init_with_zero_values() -> None:
    """Граничный случай: нулевая цена и нулевое количество допустимы при создании."""
    product = Product(name="Пустышка", description="Нет в наличии", price=0.0, quantity=0)

    assert product.price == 0.0
    assert product.quantity == 0


def test_price_is_private(product_one: Product) -> None:
    """Цена хранится в приватном атрибуте, публичный атрибут price — это геттер."""
    assert hasattr(product_one, "_Product__price")
    assert product_one._Product__price == 180000.0


def test_price_getter_returns_private_value(product_one: Product) -> None:
    """Геттер цены возвращает значение приватного атрибута."""
    assert product_one.price == product_one._Product__price == 180000.0


def test_price_setter_updates_positive_value(product_one: Product) -> None:
    """Сеттер обновляет цену, если новое значение положительное."""
    product_one.price = 150000.0

    assert product_one.price == 150000.0


@pytest.mark.parametrize("invalid_price", [0, 0.0, -1, -100.0])
def test_price_setter_rejects_non_positive(
    product_one: Product,
    invalid_price: float,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Нулевая и отрицательная цена не применяется, выводится сообщение."""
    product_one.price = invalid_price

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product_one.price == 180000.0


def test_price_setter_returns_none(product_one: Product) -> None:
    """Сеттер не возвращает значения."""
    assert product_one.price is not None
    result = product_one.__class__.price.fset(product_one, 1000.0)  # type: ignore[union-attr]
    assert result is None


def test_new_product_creates_instance() -> None:
    """new_product создаёт экземпляр Product из словаря."""
    data = {
        "name": "Iphone 15",
        "description": "512GB, Gray space",
        "price": 210000.0,
        "quantity": 8,
    }

    product = Product.new_product(data)

    assert isinstance(product, Product)
    assert product.name == "Iphone 15"
    assert product.description == "512GB, Gray space"
    assert product.price == 210000.0
    assert product.quantity == 8


def test_new_product_merges_existing_by_name(product_one: Product) -> None:
    """При совпадении имени количество суммируется, цена берётся максимальной."""
    products = [product_one]
    data = {
        "name": "Samsung Galaxy S23 Ultra",
        "description": "Другое описание",
        "price": 150000.0,
        "quantity": 3,
    }

    result = Product.new_product(data, products)

    assert result is product_one
    assert result.quantity == 8
    assert result.price == 180000.0


def test_new_product_takes_higher_price(product_one: Product) -> None:
    """Если новая цена выше существующей, применяется более высокая."""
    products = [product_one]
    data = {
        "name": "Samsung Galaxy S23 Ultra",
        "description": "Описание",
        "price": 200000.0,
        "quantity": 2,
    }

    result = Product.new_product(data, products)

    assert result is product_one
    assert result.price == 200000.0
    assert result.quantity == 7


def test_new_product_adds_when_no_duplicate(product_one: Product) -> None:
    """Если дубликата нет, создаётся новый товар, а список не меняется."""
    products = [product_one]
    data = {
        "name": '55" QLED 4K',
        "description": "Фоновая подсветка",
        "price": 123000.0,
        "quantity": 7,
    }

    result = Product.new_product(data, products)

    assert result is not product_one
    assert result.name == '55" QLED 4K'
    assert products == [product_one]
