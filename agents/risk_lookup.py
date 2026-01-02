from crewai import Agent
from utils.llm import llm
# For RAG
from tools import PDFVectorTool
import faiss
import json
from pathlib import Path
from mistralai import Mistral
import os
from dotenv import load_dotenv
load_dotenv()

vectorstore_dir = Path("vectorstore")

index = faiss.read_index(str(vectorstore_dir / "faiss.index"))

with open(vectorstore_dir / "chunks.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))

pdf_vector_tool = PDFVectorTool(
    vector_index=index,
    documents=documents,
    embeddings_model=client
)


Risk_Lookup_Agent = Agent(
    role="RiskLookupAgent",
    goal=(
        "Determine the applicant's overall risk level and applicable interest rate "
        "based strictly on bank policy documents."
    ),
    backstory=(
        "You are a policy risk analyst. "
        "You retrieve the most relevant policy clauses using semantic search "
        "and interpret them carefully. "
        "You must NOT invent policies or assumptions."
    ),
    tools=[pdf_vector_tool],
    allow_delegation=False,
    llm=llm
)
