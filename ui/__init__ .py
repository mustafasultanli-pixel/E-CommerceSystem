from services.categoryService import CategoryService
from ui.common import action


class CategoryUI:
    def __init__(self):
        self.service = CategoryService()

    def build(self, state, admin=False):
        s = self.service
        action('Show categories', state, s.getAllCategories)
        action('Search categories', state, s.searchCategory, [('Search', 'text')])
        if admin:
            fields = [('Name', 'text'), ('Description', 'text')]
            action('Add category', state, s.addCategory, fields)
            action('Update category', state, s.updateCategory, [('Category ID', 'text')] + fields)
            action('Delete category', state, s.deleteCategory, [('Category ID', 'text')])
