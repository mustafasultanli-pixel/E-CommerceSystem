import gradio as gr
from services.productService import ProductService
from ui.common import action


class ProductUI:
    def __init__(self):
        self.service = ProductService()

    def build(self, state, admin=False):
        s = self.service
        action('Show products', state, s.getAllProducts)
        action('Find product by ID', state, s.getProduct, [('Product ID', 'text')])
        action('Search products', state, s.searchProducts, [('Search', 'text')])
        if admin:
            fields = [('Name', 'text'), ('Description', 'text'), ('Price', 'number'), ('Stock', 'int'), ('Category ID', 'text')]
            action('Add product', state, s.addProduct, fields)
            action('Update product', state, s.updateProduct, [('Product ID', 'text')] + fields)
            action('Delete product', state, s.deleteProduct, [('Product ID', 'text')])
        else:
            def filterProducts(user, category, minimum, maximum, available, sort):
                return s.filterProducts(user, category or None, float(minimum) if minimum.strip() else None, float(maximum) if maximum.strip() else None, available, None if sort == 'Default' else sort)
            action('Filter products', state, filterProducts, [('Category ID (optional)', 'text'), ('Minimum price (optional)', 'text'), ('Maximum price (optional)', 'text'), ('In stock only', 'bool'), ('Sort price', ['Default', 'asc', 'desc'])])
