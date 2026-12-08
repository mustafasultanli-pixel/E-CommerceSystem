from services.cartService import CartService
from services.orderService import OrderService
from ui.common import action


class CartUI:
    def __init__(self):
        self.service = CartService()
        self.orders = OrderService()

    def build(self, state):
        s = self.service
        def showCart(user):
            cart = s.getCart(user)
            return {'items': [{'product': item.product.name, 'id': item.product.id, 'quantity': item.quantity, 'subtotal': item.getSubtotal()} for item in cart.items], 'total': cart.getTotal()}
        action('View cart', state, showCart)
        action('Add to cart', state, s.addToCart, [('Product ID', 'text'), ('Quantity', 'int')])
        action('Update quantity', state, s.updateQuantity, [('Product ID', 'text'), ('Quantity (0 removes)', 'int')])
        action('Remove item', state, s.removeFromCart, [('Product ID', 'text')])
        action('Clear cart', state, s.clearCart)
        def checkout(user, address, confirmed):
            if not confirmed:
                return 'Please confirm your order first.'
            return self.orders.checkout(user, address)
        action('Checkout', state, checkout, [('Shipping address', 'text'), ('Confirm order', 'bool')])
