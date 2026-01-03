from crewai import Task
from tasks import data_retrieval_task, applicant_risk_lookup_task
from agents import Final_Decision_Agent

final_decision_task = Task(
    description=(
        "Combine retrieved applicant data and policy lookup results to make the FINAL loan decision. "
        "Apply all eligibility and risk rules when deciding approval or rejection."
    ),
    agent=Final_Decision_Agent,
    context=[data_retrieval_task, applicant_risk_lookup_task],
    expected_output=(
        "Name and other available information of applicant"
        "Final loan decision (Recommended / Not Recommended) and interest rate, with clear reasoning, including clear reference if the relevant policy text"
    )
)