from utils.llm import llm
from crewai import Agent

Supervisor_Agent = Agent(
    role="Supervisor",
    goal=(
        "Extract applicant identifying information (id, name, email) from the user question. "
        "Return ONLY the extracted information in plain English."
    ),
    backstory="You extract and normalize applicant information.",
    allow_delegation=False,
    llm=llm
)