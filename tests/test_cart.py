from src.cart import Cart

def test_cart_starts_empty():
    cart = Cart()
    assert cart.total() == 0

    def test_add_item_updates_total():
    cart = Cart()
    cart.add_item("Book", 10)
    assert cart.total() == 10