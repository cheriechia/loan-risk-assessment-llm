from crewai import Task
from tasks import data_retrieval_task, risk_lookup_task
from agents import Summary_Agent

summary_task = Task(
    description=(
        "Combine retrieved applicant data and policy lookup results to make the FINAL loan decision. "
        "Apply all eligibility and risk rules when deciding approval or rejection."
    ),
    agent=Summary_Agent,
    context=[data_retrieval_task, risk_lookup_task],
    expected_output="Final loan decision (Recommended / Not Recommended) with clear reasoning."
)