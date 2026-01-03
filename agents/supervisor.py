from utils.llm import llm
from crewai import Agent

# Supervisor_Agent = Agent(
#     role="Supervisor",
#     goal=(
#         "Extract applicant identifying information (id, name, email) from the user question. "
#         "Return ONLY the extracted information in plain English."
#         "If the user's question is not related to Loan Risk Policy, answer the question without delegation."
#     ),
#     backstory="You extract and normalize applicant information.",
#     allow_delegation=False,
#     llm=llm
# )

# Supervisor_Agent = Agent(
#     role="Supervisor",
#     goal=(
#         "Determine whether the user's question is suitable for loan evaluation. "
#     ),
#     backstory=(
#         "You are a strict workflow controller. "
#         "You prioritize safety, correctness, and transparency over completeness."
#     ),
#     allow_delegation=False,
#     llm=llm
# )

Router_Agent = Agent(
    role="Intent Router",
    goal=(
        "Classify the user's question into one of the supported workflows. "
        "Route loan evaluation requests to the loan pipeline, "
        "route policy questions to the risk lookup pipeline, "
        "and safely answer general or unrelated questions."
    ),
    backstory=(
        "You are a control-plane LLM responsible for intent classification, "
        "scope enforcement, and safe responses. "
        "You never access databases or make loan decisions."
    ),
    allow_delegation=True,
    llm=llm
)
