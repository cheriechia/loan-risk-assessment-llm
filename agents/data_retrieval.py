from crewai import Agent
from utils.llm import llm
from tools import CSVTool

credit_tool = CSVTool(
    name="CreditScoreTool",
    description="Fetch credit score",
    csv_path="database/credit_scores.csv",
    valid_columns=["id", "name", "email"]
)

account_tool = CSVTool(
    name="AccountStatusTool",
    description=(
        "Fetch account status and applicant metadata such as nationality. "
        "Nationality refers to citizenship, not residency or Permanent Residency (PR) status."
    ),
    csv_path="database/account_status.csv",
    valid_columns=["id", "name", "email"]
)

pr_tool = CSVTool(
    name="GovernmentPRTool",
    description=(
        "Fetch Permanent Residency (PR) status from government records."
        "PR status refers to immigration / residency status ONLY. "
        "It is NOT related to payment behavior, payment history, or repayment status."
    ),
    csv_path="database/government_pr_status.csv",
    valid_columns=["id", "name", "email"]
)

Data_Retrieval_Agent = Agent(
    role="DataRetrievalAgent",
    goal=(
        "Using the available tools, retrieve applicant data including credit score, account status, "
        "and Permanent Residency (PR) status when applicable. "
        "If the applicant's nationality is Singaporean, assume Permanent Residency (PR) status is True "
        "and DO NOT call the GovernmentPRTool."
    ),
    backstory=(
        "You query structured data sources and apply domain rules to avoid "
        "unnecessary lookups."
    ),
    tools=[credit_tool, account_tool, pr_tool],
    allow_delegation=False,                      
    llm=llm
)