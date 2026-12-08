import gradio as gr
from ui.authUI import AuthUI
from ui.adminUI import AdminUI
from ui.customerUI import CustomerUI


class WebUI:
    def launch(self):
        css = '''
        .gradio-container {max-width: 1100px !important; margin: auto !important;}
        #store-title {background: #172554; padding: 24px; border-radius: 16px;}
        #store-title h1, #store-title p {color: white !important;}
        button {border-radius: 10px !important;}
        '''
        with gr.Blocks(title='E-Commerce System') as app:
            state = gr.State(None)
            gr.Markdown('# E-Commerce System\nYour online store', elem_id='store-title')
            with gr.Row():
                welcome = gr.Markdown('')
                logout = gr.Button('Logout', visible=False)
            with gr.Column(visible=False) as adminPanel:
                AdminUI().build(state)
            with gr.Column(visible=False) as customerPanel:
                CustomerUI().build(state)
            with gr.Column() as authPanel:
                AuthUI().build(state, authPanel, adminPanel, customerPanel, welcome, logout)
        app.launch(css=css, server_name='127.0.0.1', share=False, max_threads=1)


if __name__ == '__main__':
    WebUI().launch()
