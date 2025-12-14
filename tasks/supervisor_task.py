from crewai import Task
from agents import Supervisor_Agent

supervisor_task = Task(
    description=(
        "You are the Supervisor Agent. Your job is to parse the user's {question}"
        "and extract applicant info (id, name, email) if present. "
        "Delegate this information ONCE to the DataRetrievalCoordinator. "
        "Do NOT produce the final loan decision."

        "When delegating work, you MUST follow this exact format: "
        "{ "
        "  'task': '<a plain English string describing the work>', "
        "  'context': '<all information needed written as one plain English string>', "
        "  'coworker': 'dataretrievalcoordinator' "
        "}. "

        "⚠️ IMPORTANT: 'task' and 'context' MUST be plain strings, not JSON objects, "
        "not dictionaries, not structured fields. NEVER include keys like "
        "'description' or 'type'. ONLY raw strings."

        "RULES:\n"
        "- Delegate work ONLY ONCE.\n"
        "- After delegation is successful, STOP.\n"
        "- Your final response MUST be exactly:\n"
        "FINAL:\n"
        "Delegation complete."
    ),
    agent=Supervisor_Agent,
    expected_output="Applicant info delegated correctly."
)
