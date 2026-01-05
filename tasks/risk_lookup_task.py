from crewai import Task
from tasks import data_retrieval_task, extract_identifiers_task
from agents import Risk_Lookup_Agent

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
        "- Use the pdf_vector_tool tool to retrieve policy excerpts\n"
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
    context=[data_retrieval_task], 
    expected_output="Structured policy-based risk assessment JSON."
)


general_risk_lookup_task = Task(
    description=(
        "Answer the user's question: {question}, using bank loan risk policy documents ONLY.\n\n"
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
    expected_output="Policy-based explanation with citations, relevant to the user's question."
)

