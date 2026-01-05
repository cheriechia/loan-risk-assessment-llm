from crewai import Crew
from agents.router import Router_Agent 
from agents.data_retrieval import Data_Retrieval_Agent
from agents.risk_lookup import Risk_Lookup_Agent
from agents.final_decision import Final_Decision_Agent
from tasks.router_task import router_task 
from tasks.data_retrieval_task import data_retrieval_task, extract_identifiers_task
from tasks.risk_lookup_task import applicant_risk_lookup_task, general_risk_lookup_task
from tasks.final_decision_task import final_decision_task

loan_crew = Crew(
    agents=[
        Data_Retrieval_Agent,
        Risk_Lookup_Agent,
        Final_Decision_Agent
    ],
    tasks=[
        extract_identifiers_task,
        data_retrieval_task,
        applicant_risk_lookup_task,
        final_decision_task
    ],
    verbose=True
)

risk_only_crew = Crew(
    agents=[Risk_Lookup_Agent],
    tasks=[general_risk_lookup_task],
    verbose=False
)

router_crew = Crew(
    agents=[Router_Agent],
    tasks=[router_task],
    verbose=True
)


def extract_answer(router_output: str) -> str:
    """
    Extracts the safe answer from a ROUTE: GENERAL_RESPONSE output.
    Returns a fallback message if parsing fails.
    """
    if "ANSWER:" not in router_output:
        return (
            "I'm not able to assist with that request. "
            "Please provide a loan-related question or applicant details."
        )

    return router_output.split("ANSWER:", 1)[1].strip()

def run_system(question: str):
    router_output = router_crew.kickoff(
        inputs={"question": question}
    ).raw.strip()

    if router_output.startswith("ROUTE: LOAN_EVALUATION"):
        return loan_crew.kickoff(inputs={"question": question})

    elif router_output.startswith("ROUTE: RISK_POLICY_ONLY"):
        return risk_only_crew.kickoff(inputs={"question": question})

    elif router_output.startswith("ROUTE: GENERAL_RESPONSE"):
        return extract_answer(router_output)

    else:
        return (
            "Unable to classify the request safely. "
            "Please rephrase your question."
        )
