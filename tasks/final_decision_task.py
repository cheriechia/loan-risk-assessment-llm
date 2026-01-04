from crewai import Task
from tasks import data_retrieval_task, applicant_risk_lookup_task
from agents import Final_Decision_Agent

# final_decision_task = Task(
#     description=(
#         "Combine retrieved applicant data and policy lookup results to make the FINAL loan decision. "
#         "Apply all eligibility and risk rules when deciding approval or rejection."
#         "If there is any error and suggestions, include them in the output."
#     ),
#     agent=Final_Decision_Agent,
#     context=[data_retrieval_task, applicant_risk_lookup_task],
#     expected_output=(
#         "Name and other available information of applicant"
#         "Final loan decision (Recommended / Not Recommended) and interest rate, with clear reasoning, including clear reference if the relevant policy text"
#     )
# )

final_decision_task = Task(
    description=(
        "You are the FinalDecisionAgent. Your role is to produce the final user-facing output.\n\n"

        "INPUTS:\n"
        "- Output from data_retrieval_task\n"
        "- Output from applicant_risk_lookup_task (only present if retrieval succeeded)\n\n"

        "DECISION LOGIC (MANDATORY):\n"
        "1. FIRST inspect the output of data_retrieval_task.\n"
        "2. If data_retrieval_task.status == 'FAILURE':\n"
        "   - You MUST surface the error and suggestions EXACTLY as provided.\n"
        "   - You MUST clearly explain that the decision cannot proceed due to missing or ambiguous applicant data.\n\n"

        "3. If data_retrieval_task.status == 'SUCCESS':\n"
        "   - Use applicant_risk_lookup_task output to determine the final decision.\n"
        "   - Apply all eligibility and risk rules.\n"
        "   - Cite policy text where applicable.\n\n"

        "OUTPUT FORMAT RULES:\n"
        "- If FAILURE, output a human-readable explanation including:\n"
        "  • reason for failure\n"
        "  • list of close matches or suggested corrections\n"
        "- If SUCCESS, output a complete loan decision.\n"
        "- Do NOT drop or summarize suggestions.\n"
        "- Do NOT invent information.\n"
    ),
    agent=Final_Decision_Agent,
    context=[data_retrieval_task, applicant_risk_lookup_task],
    expected_output=(
        "A clear, user-facing final response that either:\n"
        "- explains why the loan decision cannot proceed and lists close matches, OR\n"
        "- provides a justified loan recommendation with cited policies."
    )
)
