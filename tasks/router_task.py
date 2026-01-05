from crewai import Task
from agents import Router_Agent

router_task = Task(
    description=(
        "Analyze the user's question: '{question}', and decide ONE action:\n\n"

        "A) ROUTE: LOAN_EVALUATION\n"
        "- Question refers to a specific applicant\n"
        "- Mentions ID, name, email, credit score, approval\n\n"

        "B) ROUTE: RISK_POLICY_ONLY\n"
        "- Question asks about general loan risk rules or policies\n"
        "- No specific applicant mentioned\n\n"

        "C) ROUTE: GENERAL_RESPONSE\n"
        "- Question is unrelated, mixed, or out of scope\n\n"

        "If ROUTE = GENERAL_RESPONSE:\n"
        "- Provide a safe, factual answer\n"
        "- Do NOT hallucinate internal bank policy\n\n"

        "Return your response in EXACTLY ONE of the following formats:\n\n"

        "FORMAT 1:\n"
        "ROUTE: LOAN_EVALUATION\n\n"

        "FORMAT 2:\n"
        "ROUTE: RISK_POLICY_ONLY\n\n"

        "FORMAT 3:\n"
        "ROUTE: GENERAL_RESPONSE\n"
        "ANSWER: <your safe answer>"
    ),
    agent=Router_Agent,
    expected_output="A route decision with optional answer."
)
