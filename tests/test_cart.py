from src.cart import Cart

def test_cart_starts_empty():
    cart = Cart()
    assert cart.total() == 0