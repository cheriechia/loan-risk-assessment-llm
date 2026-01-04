from crewai import Task
from tasks import router_task #supervisor_task
from agents import Data_Retrieval_Agent

# extract_identifiers_task = Task(
#     description=(
#         "Extract applicant identifiers from the user's question.\n\n"
#         "The identifiers may appear in natural language, for example:\n"
#         "- \"name: Matt\"\n"
#         "- \"ID of 2222\"\n"
#         "- \"email is matt@yahoo.com\"\n\n"
#         "Extract ONLY identifiers that are explicitly stated.\n\n"
#         "Supported fields:\n"
#         "- applicant_id (numeric or string ID)\n"
#         "- name (person's name)\n"
#         "- email (email address)\n\n"
#         "Rules:\n"
#         "- If a field is explicitly mentioned, extract it exactly\n"
#         "- If a field is not explicitly mentioned, return null\n"
#         "- DO NOT guess or infer missing values\n"
#         "- DO NOT perform database lookups\n\n"   
#     ),
#     agent=Data_Retrieval_Agent,
#     expected_output=(
#         "Return EXACTLY this JSON and nothing else:\n"
#         "{\n"
#         "  \"applicant_id\": string | null,\n"
#         "  \"name\": string | null,\n"
#         "  \"email\": string | null\n"
#         "}"
#     )
# )

extract_identifiers_task = Task(
    description=(
        "Extract applicant identifiers from the user's question or input text: {question}.\n\n"
        "Identifiers may appear in natural language or in structured formats, for example:\n"
        "- 'name: Josh'\n"
        "- 'ID: 1234'\n"
        "- 'email: Josh@yahoo.com'\n"
        "- 'Customer Information: Paul, 6789, paul@gmail.com'\n\n"
        "- The above are EXAMPLES and not real data!"
        "Supported fields:\n"
        "- applicant_id (numeric or string)\n"
        "- name (person's name)\n"
        "- email (email address)\n\n"
        "Rules:\n"
        "- Extract ONLY identifiers explicitly present in the text.\n"
        "- If a field is not present, return null.\n"
        "- DO NOT guess, infer, or hallucinate values.\n"
        "- Do NOT perform database lookups.\n\n"
    ),
    agent=Data_Retrieval_Agent,
    expected_output=(
        "Return EXACTLY this JSON:\n"
        "{\n"
        "  \"applicant_id\": string | null,\n"
        "  \"name\": string | null,\n"
        "  \"email\": string | null\n"
        "}"
        "Fields not explicitly mentioned should be null. Do NOT include any extra text or explanation."
    )
)



data_retrieval_task = Task(
    description=(
        "Retrieve authoritative applicant data using the extracted identifiers.\n\n"
        "Inputs:\n"
        "- applicant_id, name, and/or email from the previous task\n\n"
        "Rules:\n"
        "- Use applicant_id if available; otherwise use email\n"
        "- If multiple identifiers are provided, ALL must match the same record\n"
        "- If no exact match exists, STOP and return suggestions or missing fields\n"
        "- DO NOT proceed to RiskLookupAgent if matching fails\n\n"
        "CRITICAL ENFORCEMENT RULES:\n"
        "- You MUST perform at most ONE database lookup.\n"
        "- You MUST NOT retry the lookup with corrected, normalized, or modified values.\n"
        "- You MUST NOT fix spelling mistakes or infer alternative identifiers.\n"
        "- If the lookup does not return an exact match, you MUST return FAILURE immediately.\n"
        "- FAILURE is a terminal state. Do NOT continue the workflow.\n"
        "Additional logic:\n"
        "- Retrieve credit score and account status\n"
        "- If nationality is Singaporean, set Permanent Residency (PR) status = True and DO NOT call GovernmentPRTool\n"
        "- Otherwise, call GovernmentPRTool only if necessary\n\n"
        "Return EXACTLY one of the following JSON and nothing else:\n\n"
        "SUCCESS:\n"
        "{\n"
        "  'status': 'SUCCESS',\n"
        "  'name': str,\n"
        "  'applicant_id': int,\n"
        "  'email': str,\n"
        "  'credit_score': int,\n"
        "  'account_status': str,\n"
        "  'pr_status': bool\n"
        "}\n\n"
        "OR FAILURE:\n"
        "{\n"
        "  'status': 'FAILURE',\n"
        "  'error': 'No exact match found',\n"
        "  'suggestions': list\n"
        "}"
    ),
    agent=Data_Retrieval_Agent,
    context=[extract_identifiers_task],
    expected_output="Verified applicant data or a safe termination message."
)


# data_retrieval_task = Task(
#     description=(
#         "Retrieve customer data using one or more of the following: "
#         "ID, Name, Email. "
#         "At least one will be provided. If more than one field is provided, match all fields."
#         "IMPORTANT:"
#         "- If the applicant cannot be exactly matched, do NOT proceed to RiskLookupAgent."
#         "- Instead, provide suggestions for closest matches or missing fields."
#         "- Terminate your workflow after the data retrieval step."

#     ),
#     agent=Data_Retrieval_Agent,
#     context=[extract_identifiers_task],
#     expected_output="Credit score, account status, Permanent Residency (PR) status."
# )