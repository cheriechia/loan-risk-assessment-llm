from crewai import Task
from tasks import supervisor_task
from agents import Data_Retrieval_Agent

data_retrieval_task = Task(
    description=(
        "Retrieve customer data using one or more of the following: "
        "ID, Name, Email. "
        "At least one will be provided. If more than one field is provided, match all fields."
    ),
    agent=Data_Retrieval_Agent,
    context=[supervisor_task],
    expected_output="Credit score, account status, Permanent Residency (PR) status."
)