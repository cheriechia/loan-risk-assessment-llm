import gradio as gr
from crew import loan_crew

def run_loan_assessment(user_input):
    result = loan_crew.kickoff(inputs={"question": user_input})
    # # question = "Customer Information: Loren, 1111, loren@gmail.com"
    # # question = "Customer Information: Matt, 2222, matt@yahoo.com"
    # question = "Customer Information: Andy, 4444, andy@gmail.com"
    # result = loan_crew.kickoff(inputs={'question': question})
    # print(result)
    return result

gr.Interface(
    fn=run_loan_assessment,
    inputs=gr.Textbox(label="Loan Application Query"),
    outputs=gr.Textbox(label="Decision"),
    title="Loan Risk Assessment System"
).launch()
