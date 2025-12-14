import gradio as gr
from crew import loan_crew

def run_loan_assessment(user_input):
    result = loan_crew.kickoff(inputs={"question": user_input})
    return result

gr.Interface(
    fn=run_loan_assessment,
    inputs=gr.Textbox(label="Loan Application Query"),
    outputs=gr.Textbox(label="Decision"),
    title="Loan Risk Assessment System"
).launch()
