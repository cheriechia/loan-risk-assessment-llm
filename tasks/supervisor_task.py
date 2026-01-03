from crewai import Task
from agents import Router_Agent #Supervisor_Agent

# supervisor_task = Task(
#     description=(
#         "You are the Supervisor Agent. Your job is to parse the user's {question}"
#         "and extract applicant info (id, name, email) if present. "
#         "Delegate this information ONCE to the DataRetrievalCoordinator. "
#         "Do NOT produce the final loan decision."

#         "When delegating work, you MUST follow this exact format: "
#         "{ "
#         "  'task': '<a plain English string describing the work>', "
#         "  'context': '<all information needed written as one plain English string>', "
#         "  'coworker': 'dataretrievalcoordinator' "
#         "}. "

#         "⚠️ IMPORTANT: 'task' and 'context' MUST be plain strings, not JSON objects, "
#         "not dictionaries, not structured fields. NEVER include keys like "
#         "'description' or 'type'. ONLY raw strings."

#         "RULES:\n"
#         "- Delegate work ONLY ONCE.\n"
#         "- After delegation is successful, STOP.\n"
#         "- Your final response MUST be exactly:\n"
#         "FINAL:\n"
#         "Delegation complete."
#     ),
#     agent=Supervisor_Agent,
#     expected_output="Applicant info delegated correctly."
# )

# supervisor_task = Task(
#     description=(
#         "You are the Supervisor Agent.\n\n"
#         "Step 1: Examine the user's question {question}.\n"
#         "- If it clearly refers to a specific loan applicant AND contains at least one "
#         "identifier (id, name, or email), extract the identifiers.\n"
#         "- If identifiers are missing, ambiguous, or the question is unrelated, STOP.\n\n"

#         "Step 2: Only if Step 1 succeeds, delegate EXACTLY ONCE to the DataRetrievalAgent.\n\n"

#         "Rules:\n"
#         "- Do NOT guess missing identifiers.\n"
#         "- Do NOT answer general questions.\n"
#         "- Do NOT proceed if input is unclear.\n\n"

#         "Delegation format (exact):\n"
#         "{ "
#         "'task': '<plain English task>', "
#         "'context': '<plain English extracted identifiers>', "
#         "'coworker': 'DataRetrievalAgent' "
#         "}\n\n"

#         "Final output:\n"
#         "- If delegated: 'FINAL: Delegation complete.'\n"
#         "- If not delegated: 'FINAL: Unable to proceed due to insufficient or unclear information.'"
#     ),
#     agent=Supervisor_Agent,
#     expected_output="Delegation decision made safely."
# )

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
