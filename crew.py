from crewai import Crew
from agents.supervisor import Supervisor_Agent
from agents.data_retrieval import Data_Retrieval_Agent
from agents.risk_lookup import Risk_Lookup_Agent
from agents.final_decision import Final_Decision_Agent
from tasks.supervisor_task import supervisor_task
from tasks.data_retrieval_task import data_retrieval_task
from tasks.risk_lookup_task import risk_lookup_task
from tasks.final_decision_task import final_decision_task

loan_crew = Crew(
    agents=[Supervisor_Agent, Data_Retrieval_Agent,
            Risk_Lookup_Agent, Final_Decision_Agent],
    tasks=[supervisor_task, data_retrieval_task, risk_lookup_task, final_decision_task],
    verbose=True
)

