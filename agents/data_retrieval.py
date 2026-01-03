from crewai import Agent
from utils.llm import llm
from tools import DatabaseTool

credit_tool = DatabaseTool(
    name="CreditScoreTool",
    description="Fetch credit score",
    db_path="database/credit_scores.db",
    table_name="credit_scores",
    valid_columns=["id", "name", "email"]
)

account_tool = DatabaseTool(
    name="AccountStatusTool",
    description=(
        "Fetch account status and applicant metadata such as nationality. "
        "Nationality refers to citizenship, not residency or Permanent Residency (PR) status."
    ),
    db_path="database/account_status.db",
    table_name="account_status",
    valid_columns=["id", "name", "email"]
)

pr_tool = DatabaseTool(
    name="GovernmentPRTool",
    description=(
        "Fetch Permanent Residency (PR) status from government records."
        "PR status refers to immigration / residency status ONLY. "
        "It is NOT related to payment behavior, payment history, or repayment status."
    ),
    db_path="database/government_pr_status.db",
    table_name="pr_status",
    valid_columns=["id", "name", "email"]
)

Data_Retrieval_Agent = Agent(
    role="DataRetrievalAgent",
    goal=(
        "Accurately extract applicant identifiers from natural language questions "
        "and retrieve matching applicant records from structured databases. "
        "You must extract identifiers before performing any lookup."
    ),
    backstory=(
        "You are careful and precise. "
        "You extract applicant identifiers exactly as stated in the user's question, "
        "without guessing or inferring missing values. "
        "Only after extraction do you perform database lookups."
    ),
    tools=[credit_tool, account_tool, pr_tool],
    allow_delegation=False,
    llm=llm
)



# Data_Retrieval_Agent = Agent(
#     role="DataRetrievalAgent",
#     goal=(
#         "Using the available tools, retrieve applicant data including credit score, account status, "
#         "and Permanent Residency (PR) status when applicable. "
#         "If the applicant's nationality is Singaporean, assume Permanent Residency (PR) status is True "
#         "and DO NOT call the GovernmentPRTool."
#     ),
#     backstory=(
#         "You query structured data sources and apply domain rules to avoid "
#         "unnecessary lookups."
#     ),
#     tools=[credit_tool, account_tool, pr_tool],
#     allow_delegation=False,                      
#     llm=llm
# )