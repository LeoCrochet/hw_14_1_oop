"""Тесты класса Category."""

from src.category import Category
from src.product import Product


def test_category_init_sets_all_fields(product_one: Product, product_two: Product) -> None:
    """Проверить, что название и описание сохранены, а товары доступны через геттер."""
    category = Category(
        name="Смартфоны",
        description="Смартфоны для повседневного использования",
        products=[product_one, product_two],
    )

    assert category.name == "Смартфоны"
    assert category.description == "Смартфоны для повседневного использования"
    assert isinstance(category.products, str)
    assert category.products.count("\n") == 2


def test_category_products_private(product_one: Product) -> None:
    """Прямой доступ к приватному атрибуту списка товаров недоступен."""
    category = Category(name="Смартфоны", description="Описание", products=[product_one])

    assert not hasattr(category, "products") or isinstance(category.products, str)
    assert hasattr(category, "_Category__products")


def test_category_products_getter_format(product_one: Product) -> None:
    """Геттер возвращает строку строго по шаблону для каждого товара."""
    category = Category(name="Смартфоны", description="Описание", products=[product_one])

    expected = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт.\n"
    assert category.products == expected


def test_category_products_getter_multiple(product_one: Product, product_two: Product) -> None:
    """Строка содержит все товары категории в порядке добавления."""
    category = Category(name="Смартфоны", description="Описание", products=[product_one, product_two])

    expected = "Samsung Galaxy S23 Ultra, 180000 руб. Остаток: 5 шт.\n" "Iphone 15, 210000 руб. Остаток: 8 шт.\n"
    assert category.products == expected


def test_category_with_empty_product_list() -> None:
    """Пустая категория допустима и не увеличивает product_count."""
    category = Category(name="Пустая", description="Пока без товаров", products=[])

    assert category.products == ""
    assert Category.category_count == 1
    assert Category.product_count == 0


def test_add_product_appends_and_returns_none(product_one: Product, product_two: Product) -> None:
    """add_product добавляет товар и ничего не возвращает."""
    category = Category(name="Смартфоны", description="Описание", products=[product_one])

    result = category.add_product(product_two)

    assert result is None
    assert category._Category__products == [product_one, product_two]
    assert "Iphone 15" in category.products


def test_add_product_increments_product_count(product_one: Product, product_two: Product) -> None:
    """add_product увеличивает класс-атрибут product_count на 1."""
    category = Category(name="Смартфоны", description="Описание", products=[product_one])
    assert Category.product_count == 1

    category.add_product(product_two)

    assert Category.product_count == 2


def test_category_count_after_one_category(product_one: Product, product_two: Product) -> None:
    """После создания одной категории category_count равен 1, product_count — числу товаров."""
    Category(name="Смартфоны", description="Описание", products=[product_one, product_two])

    assert Category.category_count == 1
    assert Category.product_count == 2


def test_category_count_after_two_categories(product_one: Product, product_two: Product) -> None:
    """Счётчики складываются по всем созданным категориям и товарам."""
    first = Category(name="Смартфоны", description="Описание", products=[product_one, product_two])
    Category(name="Телевизоры", description="Описание", products=[product_one])

    assert Category.category_count == 2
    assert Category.product_count == 3
    assert first.category_count == 2
    assert first.product_count == 3
