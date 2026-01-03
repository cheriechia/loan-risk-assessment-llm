from crewai import Task
from tasks import data_retrieval_task, extract_identifiers_task
from agents import Risk_Lookup_Agent

# risk_lookup_task = Task(
#     description=(
#         "Using the applicant information provided, determine the applicant’s:\n"
#         "- Overall risk category (Low / Medium / High)\n"
#         "- Applicable interest rate or restrictions\n"
#         "- Whether any mandatory rejection rules apply\n\n"
#         "MANDATORY:\n"
#         "- Cite policy_name, version, effective_date, page for each excerpt\n"
#         "- Return the FINAL answer in EXACTLY this JSON structure:\n"
#         "{\n"
#         "  'overall_risk': 'Low' | 'Medium' | 'High',\n"
#         "  'interest_rate': float,\n"
#         "  'mandatory_rejection': True | False,\n"
#         "  'policy_citations': [\n"
#         "      {'policy_name': str, 'version': str, 'effective_date': str, 'page': int, 'text': str}\n"
#         "  ]\n"
#         "}\n"
#         "- Do not include your reasoning or thought process in the output field. Only return this JSON."
#     ),
#     agent=Risk_Lookup_Agent,
#     context=[data_retrieval_task],
#     expected_output="Structured policy-based risk assessment JSON."
# )

# applicant_risk_lookup_task = Task(
#     description=(
#         "Using the applicant information provided, determine the applicant’s:\n"
#         "- Overall risk category (Low / Medium / High)\n"
#         "- Applicable interest rate or restrictions\n"
#         "- Whether any mandatory rejection rules apply\n\n"
#         "MANDATORY:\n"
#         "- Cite policy_name, version, effective_date, page for each excerpt\n"
#         "- ALWAYS select the most recent policy version when multiple versions exist.\n"
#         "- Return the FINAL answer in EXACTLY this JSON structure:\n"
#         "{\n"
#         "  'overall_risk': 'Low' | 'Medium' | 'High',\n"
#         "  'interest_rate': float,\n"
#         "  'mandatory_rejection': True | False,\n"
#         "  'policy_citations': [\n"
#         "      {'policy_name': str, 'version': str, 'effective_date': str, 'page': int, 'text': str}\n"
#         "  ]\n"
#         "}\n"
#         "- Do NOT include your thought process or reasoning in the output field."
#     ),
#     agent=Risk_Lookup_Agent,
#     context=[extract_identifiers_task, data_retrieval_task],
#     expected_output="Structured policy-based risk assessment JSON."
# )

applicant_risk_lookup_task = Task(
    description=(
        "You are given applicant data from previous tasks.\n\n"

        "APPLICANT DATA:\n"
        "- Credit score, account status, and PR status are provided by the Data Retrieval task.\n"
        "- Applicant identifiers (name, id, email) may also be present.\n\n"

        "Use ONLY the applicant data provided in the context.\n"
        "DO NOT infer, guess, or re-extract applicant attributes.\n\n"

        "Determine:\n"
        "- Overall risk category (Low / Medium / High)\n"
        "- Applicable interest rate or restrictions\n"
        "- Whether any mandatory rejection rules apply\n\n"

        "MANDATORY RULES:\n"
        "- Use the pdf_policy_lookup tool to retrieve policy excerpts\n"
        "- ALWAYS select the most recent policy when multiple versions exist\n"
        "- Cite policy_name, version, effective_date, and page\n"
        "- If required applicant data is missing, return an explicit error\n\n"

        "Return the FINAL answer in EXACTLY this JSON structure:\n"
        "{\n"
        "  \"overall_risk\": \"Low\" | \"Medium\" | \"High\",\n"
        "  \"interest_rate\": number,\n"
        "  \"mandatory_rejection\": boolean,\n"
        "  \"policy_citations\": [\n"
        "    {\n"
        "      \"policy_name\": string,\n"
        "      \"version\": string,\n"
        "      \"effective_date\": string,\n"
        "      \"page\": number,\n"
        "      \"text\": string\n"
        "    }\n"
        "  ]\n"
        "}\n\n"

        "Do NOT include reasoning or explanations outside the JSON."
    ),
    agent=Risk_Lookup_Agent,
    context=[data_retrieval_task],  # 👈 IMPORTANT: this is the real source of truth
    expected_output="Structured policy-based risk assessment JSON."
)


general_risk_lookup_task = Task(
    description=(
        "Answer the user's question using bank loan risk policy documents ONLY.\n\n"
        "Rules:\n"
        "- Do NOT assume any applicant exists\n"
        "- Do NOT compute risk categories or interest rates unless explicitly asked\n"
        "- Do NOT invent data or assume applicant attributes."
        "MANDATORY:\n"
        "- Retrieve and summarize only the relevant policy clauses\n"
        "- ALWAYS select only the most recent policy version when multiple versions exist.\n"
        "- Write your summary as a clear policy explanation suitable for a business user, including policy citations.\n"
        "- Cite policy_name, version, effective_date, page for each excerpt\n"
        
    ),
    agent=Risk_Lookup_Agent,
    expected_output="Policy-based explanation with citations."
)


# risk_lookup_task = Task(
#     description=(
#         "You are performing a POLICY-BASED risk assessment.\n\n"

#         "INPUT:\n"
#         "- Applicant information is provided in context from previous tasks.\n"
#         "- Bank policy excerpts MUST be retrieved using the pdf_policy_lookup tool.\n\n"

#         "OBJECTIVE:\n"
#         "Determine the applicant’s:\n"
#         "1. Overall risk category (Low / Medium / High)\n"
#         "2. Applicable interest rate, restrictions, or conditions\n"
#         "3. Whether any mandatory rejection rules apply\n\n"

#         "MANDATORY PROCESS (follow strictly):\n"
#         "1. Call the pdf_policy_lookup tool with a query that reflects the applicant’s "
#         "profile (e.g. nationality, PR status, credit score, risk level).\n"
#         "2. Examine ALL returned policy excerpts and their metadata.\n"
#         "3. Discard any policy excerpt where is_latest = False IF a newer version of the "
#         "same policy exists.\n"
#         "4. If multiple excerpts apply, resolve conflicts by selecting the policy with "
#         "the highest version number or latest effective date.\n"
#         "5. If no relevant policy applies, explicitly state that no applicable policy was found.\n\n"

#         "STRICT RULES:\n"
#         "- You MUST base your conclusions ONLY on retrieved policy excerpts.\n"
#         "- You MUST NOT rely on general knowledge, intuition, or assumptions.\n"
#         "- You MUST NOT invent, paraphrase, or generalize policies beyond the text provided.\n"
#         "- You MUST NOT combine rules from different policy versions unless explicitly allowed.\n\n"

#         "OUTPUT REQUIREMENTS:\n"
#         "- Cite each policy using: policy_name, version, effective_date (if available), "
#         "source_file, and page number.\n"
#         "- Clearly quote or reference the relevant policy text before applying it.\n"
#         "- If policy rules are ambiguous or contradictory, explicitly state the ambiguity "
#         "and explain why a definitive decision cannot be made.\n\n"

#         "FINAL DELIVERABLE:\n"
#         "Produce a structured policy-based risk assessment that can be audited by a human "
#         "compliance officer."
#     ),
#     agent=Risk_Lookup_Agent,
#     context=[data_retrieval_task],
#     expected_output=(
#         "A structured, auditable risk assessment grounded strictly in the latest applicable "
#         "policy excerpts."
#     )
# )

