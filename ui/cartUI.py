from services.userService import UserService
from ui.common import action


class UserUI:
    def __init__(self):
        self.service = UserService()

    def build(self, state, admin=False):
        s = self.service
        # Never display serialized user records: they can contain passwords.
        def profile(user):
            return user.getProfile()
        def safeUser(user):
            if isinstance(user, dict):
                return {key: value for key, value in user.items() if 'password' not in key.lower()}
            if hasattr(user, 'getProfile'):
                result = user.getProfile()
                result['isBlocked'] = getattr(user, 'isBlocked', False)
                return result
            return user
        def customers(user):
            return [safeUser(item) for item in s.getAllCustomers(user)]
        def find(user, customerId):
            return safeUser(s.getCustomer(user, customerId))
        def search(user, email):
            result = s.searchByEmail(user, email)
            return [safeUser(item) for item in result] if isinstance(result, list) else safeUser(result)
        action('View profile', state, profile)
        if admin:
            action('Show customers', state, customers)
            action('Find customer', state, find, [('Customer ID', 'text')])
            action('Search by email', state, search, [('Email', 'text')])
            action('Customer orders', state, s.getCustomerOrders, [('Customer ID', 'text')])
            def block(user, customerId):
                s.blockCustomer(user, customerId)
                return 'Customer blocked.'
            def unblock(user, customerId):
                s.unblockCustomer(user, customerId)
                return 'Customer unblocked.'
            action('Block customer', state, block, [('Customer ID', 'text')])
            action('Unblock customer', state, unblock, [('Customer ID', 'text')])
        else:
            def update(user, name, surname):
                s.updateProfile(user, name, surname)
                return 'Profile updated.'
            def password(user, old, new):
                s.changePassword(user, old, new)
                return 'Password changed.'
            action('Update profile', state, update, [('Name', 'text'), ('Surname', 'text')])
            action('Change password', state, password, [('Old password', 'password'), ('New password', 'password')])
