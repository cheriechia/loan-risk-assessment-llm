from crewai import Task
from tasks import data_retrieval_task
from agents import Risk_Lookup_Agent

risk_lookup_task = Task(
    description=(
        "Determine the applicant's overall risk, and then the applicant's interest rate by: "
        "1. Listing all PDFs in the 'policies' folder, by using ListPoliciesTool. "
        "2. Filtering for file(s) whose name contains the information required (risk or interest rate). "
        "3. From the list of files from Step 2, selecting the latest version based on the filename. "
        "4. Using PolicyPDFTool with the chosen file in Step 3, to extract all rows that contain relevant keywords like 'Overall Risk' or 'Interest Rate'. "
        "5. Use the extracted data to determine the applicant's overall risk, and then the applicant's interest rate."
    ),
    agent=Risk_Lookup_Agent,
    context=[data_retrieval_task],
    expected_output="Overall risk and interest rate."
)