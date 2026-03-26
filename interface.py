import gradio
def display(a):
    return a
gf = gradio.Interface(
    fn=display,
    inputs=gradio.Number(),
    outputs=gradio.Text(value=1)
)
gf.launch(share=True)