import gradio as gr
from exceptions.customExceptions import EcommerceError
import json


def display(value):
    if value is None:
        return 'Done.'
    if hasattr(value, 'toDict'):
        value = value.toDict()
    if isinstance(value, list):
        value = [item.toDict() if hasattr(item, 'toDict') else item for item in value]
    if isinstance(value, (dict, list)):
        return json.dumps(value, indent=2, ensure_ascii=False)
    return str(value)


def action(title, state, method, fields=(), success='Done.'):
    with gr.Group():
        gr.Markdown('### ' + title)
        inputs = []
        for label, kind in fields:
            if kind == 'int':
                inputs.append(gr.Number(label=label, precision=0, value=0))
            elif kind == 'number':
                inputs.append(gr.Number(label=label, value=0))
            elif kind == 'password':
                inputs.append(gr.Textbox(label=label, type='password'))
            elif kind == 'bool':
                inputs.append(gr.Checkbox(label=label))
            elif isinstance(kind, list):
                inputs.append(gr.Dropdown(kind, label=label, value=kind[0]))
            else:
                inputs.append(gr.Textbox(label=label))
        button = gr.Button(title, variant='primary')
        output = gr.Textbox(label='Result', interactive=False, lines=5)

        def run(user, *values):
            if user is None:
                return 'Please log in first.'
            try:
                values = [int(v) if kind == 'int' and v is not None and int(v) == v else v for v, (_, kind) in zip(values, fields)]
                result = method(user, *values)
                return success if result is None else display(result)
            except (EcommerceError, ValueError, TypeError) as error:
                return str(error)

        button.click(run, inputs=[state] + inputs, outputs=output)
