import gradio as gr
from services.userService import UserService
from ui.common import action
from ui.productUI import ProductUI
from ui.categoryUI import CategoryUI
from ui.orderUI import OrderUI
from ui.userUI import UserUI


class AdminUI:
    def build(self, state):
        gr.Markdown('## Admin dashboard')
        with gr.Tab('Statistics'):
            action('Refresh statistics', state, UserService().getStatistics)
        with gr.Tab('Products'):
            ProductUI().build(state, True)
        with gr.Tab('Categories'):
            CategoryUI().build(state, True)
        with gr.Tab('Orders'):
            OrderUI().build(state, True)
        with gr.Tab('Customers'):
            UserUI().build(state, True)
