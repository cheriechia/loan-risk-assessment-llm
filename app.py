import gradio as gr
# from crew import loan_crew
from crew import run_system

def run_loan_assessment(user_input):
    result = run_system(user_input)
    return result

gr.Interface(
    fn=run_loan_assessment,
    inputs=gr.Textbox(
        label="Loan Application Query",
        lines=6,            
        placeholder="Enter loan application details here..."
    ),
    outputs=gr.Textbox(
        label="Decision",
        lines=10            
    ),
    title="Loan Risk Assessment System"
).launch()

