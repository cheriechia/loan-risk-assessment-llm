from crewai import Crew
from agents.supervisor import Supervisor_Agent
from agents.data_retrieval import Data_Retrieval_Agent
from agents.risk_lookup import Risk_Lookup_Agent
from agents.summary import Summary_Agent
from tasks.supervisor_task import supervisor_task
from tasks.data_retrieval_task import data_retrieval_task
from tasks.risk_lookup_task import risk_lookup_task
from tasks.summary_task import summary_task

loan_crew = Crew(
    agents=[Supervisor_Agent, Data_Retrieval_Agent,
            Risk_Lookup_Agent, Summary_Agent],
    tasks=[supervisor_task, data_retrieval_task, risk_lookup_task, summary_task],
    verbose=True
)

