from crewai import Agent
from utils.llm import llm
from tools import PolicyPDFTool, ListPoliciesTool

pdf_tool = PolicyPDFTool(folder_path="policies")

list_file_tool = ListPoliciesTool(folder_path="policies")

Risk_Lookup_Agent = Agent(
    role="RiskLookupAgent",
    goal="Determine the applicant's overall risk and applicable interest rate from policy PDFs.",
    backstory="You search the policies folder for the relevant PDF and extract the correct information.",
    tools=[pdf_tool, list_file_tool], 
    allow_delegation=False,
    llm=llm
)