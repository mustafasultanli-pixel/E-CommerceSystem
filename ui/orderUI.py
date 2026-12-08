import gradio as gr
from ui.productUI import ProductUI
from ui.categoryUI import CategoryUI
from ui.cartUI import CartUI
from ui.orderUI import OrderUI
from ui.userUI import UserUI


class CustomerUI:
    def build(self, state):
        gr.Markdown('## Customer dashboard')
        with gr.Tab('Shop'):
            ProductUI().build(state)
        with gr.Tab('Categories'):
            CategoryUI().build(state)
        with gr.Tab('Cart'):
            CartUI().build(state)
        with gr.Tab('My orders'):
            OrderUI().build(state)
        with gr.Tab('My profile'):
            UserUI().build(state)
