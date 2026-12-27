from models.product import Product
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage


def test_add_product_to_cart_success(authenticated_driver):
    catalog_page = CatalogPage(authenticated_driver)
    cart_page = CartPage(authenticated_driver)
    product = Product(name="Computing and Internet")

    cart_page.clear_cart()
    catalog_page.open_books_category()
    catalog_page.add_product_to_cart(product.name)

    assert (
        "The product has been added to your shopping cart"
        in catalog_page.get_notification_text()
    )
    assert catalog_page.get_cart_quantity() == 1

    cart_page.open_cart()
    assert product.name in cart_page.get_cart_item_names()

    cart_page.clear_cart()


def test_add_multiple_products_to_cart(authenticated_driver):
    catalog_page = CatalogPage(authenticated_driver)
    cart_page = CartPage(authenticated_driver)
    first_product = Product(name="Computing and Internet")
    second_product = Product(name="Fiction")

    cart_page.clear_cart()
    catalog_page.open_books_category()
    catalog_page.add_product_to_cart(first_product.name)
    catalog_page.close_notification()
    catalog_page.add_product_to_cart(second_product.name)

    assert catalog_page.get_cart_quantity() == 2

    cart_page.open_cart()
    item_names = cart_page.get_cart_item_names()
    assert first_product.name in item_names
    assert second_product.name in item_names

    cart_page.clear_cart()


def test_remove_product_from_cart_success(authenticated_driver):
    catalog_page = CatalogPage(authenticated_driver)
    cart_page = CartPage(authenticated_driver)
    product = Product(name="Computing and Internet")

    cart_page.clear_cart()
    catalog_page.open_books_category()
    catalog_page.add_product_to_cart(product.name)

    cart_page.open_cart()
    cart_page.remove_product(product.name)

    assert cart_page.is_cart_empty() is True
    assert cart_page.get_cart_quantity() == 0


def test_remove_one_of_multiple_products_from_cart(authenticated_driver):
    catalog_page = CatalogPage(authenticated_driver)
    cart_page = CartPage(authenticated_driver)
    first_product = Product(name="Computing and Internet")
    second_product = Product(name="Fiction")

    cart_page.clear_cart()
    catalog_page.open_books_category()
    catalog_page.add_product_to_cart(first_product.name)
    catalog_page.close_notification()
    catalog_page.add_product_to_cart(second_product.name)

    cart_page.open_cart()
    cart_page.remove_product(first_product.name)

    item_names = cart_page.get_cart_item_names()
    assert first_product.name not in item_names
    assert second_product.name in item_names
    assert cart_page.get_cart_quantity() == 1

    cart_page.clear_cart()
