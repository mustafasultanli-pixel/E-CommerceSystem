import gradio as gr
from services.authService import AuthService
from exceptions.customExceptions import EcommerceError


class AuthUI:
    def __init__(self):
        self.service = AuthService()

    def build(self, state, authPanel, adminPanel, customerPanel, welcome, logoutButton):
        with gr.Tab('Login'):
            email = gr.Textbox(label='Email')
            password = gr.Textbox(label='Password', type='password')
            login = gr.Button('Sign in', variant='primary')
            message = gr.Markdown()
        with gr.Tab('Register'):
            name = gr.Textbox(label='Name')
            surname = gr.Textbox(label='Surname')
            regEmail = gr.Textbox(label='Email')
            regPassword = gr.Textbox(label='Password', type='password')
            confirm = gr.Textbox(label='Confirm password', type='password')
            register = gr.Button('Create account', variant='primary')
            regMessage = gr.Markdown()

        def signIn(email, password):
            try:
                user = self.service.login(email, password)
                return user, gr.update(visible=False), gr.update(visible=user.role == 'admin'), gr.update(visible=user.role == 'customer'), 'Welcome, ' + user.getFullname(), gr.update(visible=True), '', ''
            except EcommerceError as error:
                return None, gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), '', gr.update(visible=False), str(error), ''

        def signUp(name, surname, email, password, confirm):
            try:
                self.service.register(name, surname, email, password, confirm)
                return 'Account created. You can now log in.', '', ''
            except EcommerceError as error:
                return str(error), '', ''

        def signOut():
            return None, gr.update(visible=True), gr.update(visible=False), gr.update(visible=False), '', gr.update(visible=False), '', ''

        login.click(signIn, [email, password], [state, authPanel, adminPanel, customerPanel, welcome, logoutButton, message, password])
        register.click(signUp, [name, surname, regEmail, regPassword, confirm], [regMessage, regPassword, confirm])
        logoutButton.click(signOut, [], [state, authPanel, adminPanel, customerPanel, welcome, logoutButton, message, password])
