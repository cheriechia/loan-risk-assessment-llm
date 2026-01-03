from crewai import Task
from tasks import router_task #supervisor_task
from agents import Data_Retrieval_Agent

data_retrieval_task = Task(
    description=(
        "Retrieve customer data using one or more of the following: "
        "ID, Name, Email. "
        "At least one will be provided. If more than one field is provided, match all fields."
        "IMPORTANT:"
        "- If the applicant cannot be exactly matched, do NOT proceed to RiskLookupAgent."
        "- Instead, provide suggestions for closest matches or missing fields."
        "- Terminate your workflow after the data retrieval step."

    ),
    agent=Data_Retrieval_Agent,
    context=[router_task],
    expected_output="Credit score, account status, Permanent Residency (PR) status."
)