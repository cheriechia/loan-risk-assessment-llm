from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from mistralai import Mistral
import numpy as np
import json
import faiss
import os
import re
from datetime import datetime
from collections import defaultdict
from dotenv import load_dotenv

# --------------------------------------------------
# Setup
# --------------------------------------------------
load_dotenv()
client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))

pdf_folder = Path("policies/")
vectorstore_dir = Path("vectorstore/")
vectorstore_dir.mkdir(exist_ok=True)

# --------------------------------------------------
# Helpers
# --------------------------------------------------
def parse_version(filename: str) -> int:
    """Extract v<number> from filename"""
    match = re.search(r"v(\d+)", filename.lower())
    return int(match.group(1)) if match else 0


def parse_date(filename: str):
    """Extract YYYY-MM-DD from filename if present"""
    match = re.search(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})", pdf_file.name)
    if match:
        month_str, year_str = match.groups()
        effective_date = datetime.strptime(f"{month_str} {year_str}", "%b %Y").date()
    else:
        effective_date = None
    return effective_date


def parse_policy_name(filename: str) -> str:
    """loan_policy_v3_2024-09-01.pdf → loan_policy"""
    return filename.lower().split("_v")[0]

def mark_latest_policies(documents):
    """
    Adds `is_latest` = True to the most recent version of each policy.
    
    Expects each document dict to have:
        - 'policy_name' (base name without date)
        - 'effective_date' (ISO string or None)
    
    Modifies the documents list in-place.
    """
    # Group documents by base policy name
    policies = defaultdict(list)
    for doc in documents:
        # remove date suffix from policy name
        base_name = doc["policy_name"].rsplit(" ", 1)[0]
        policies[base_name].append(doc)
    
    # Mark the latest by effective_date
    for base_name, docs in policies.items():
        latest_doc = max(
            docs,
            key=lambda x: datetime.fromisoformat(x["effective_date"])
            if x["effective_date"] else datetime.min
        )
        latest_doc["is_latest"] = True
    
    return documents

# --------------------------------------------------
# 1️⃣ Identify latest policy versions
# --------------------------------------------------
policy_versions = {}

for pdf in pdf_folder.glob("*.pdf"):
    name = parse_policy_name(pdf.name)
    version = parse_version(pdf.name)

    if name not in policy_versions or version > policy_versions[name]["version"]:
        policy_versions[name] = {
            "version": version,
            "filename": pdf.name
        }

# --------------------------------------------------
# 2️⃣ Load PDFs, split, attach metadata
# --------------------------------------------------
documents = []
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

for pdf_file in pdf_folder.glob("*.pdf"):
    loader = PyPDFLoader(str(pdf_file))
    docs = loader.load()
    split_docs = splitter.split_documents(docs)

    policy_name = parse_policy_name(pdf_file.name)
    version = parse_version(pdf_file.name)
    effective_date = parse_date(pdf_file.name)
    effective_date = effective_date.isoformat() if effective_date else None # convert for comparison
    # is_latest = pdf_file.name == policy_versions[policy_name]["filename"]

    for d in split_docs:
        documents.append({
            "text": d.page_content,
            "policy_name": policy_name,
            "version": version,
            "effective_date": effective_date,
            "is_latest": False,
            "source_file": pdf_file.name,
            "page": d.metadata.get("page")
        })

# Mark all latest chunks
documents = mark_latest_policies(documents)

# --------------------------------------------------
# 3️⃣ Embed text chunks
# --------------------------------------------------
chunks = [doc["text"] for doc in documents]

batch_size = 50
embeddings = []

for i in range(0, len(chunks), batch_size):
    batch = chunks[i:i + batch_size]
    resp = client.embeddings.create(model="mistral-embed", inputs=batch)
    embeddings.extend([item.embedding for item in resp.data])

embeddings = np.array(embeddings).astype("float32")

# --------------------------------------------------
# 4️⃣ Build FAISS index
# --------------------------------------------------
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# --------------------------------------------------
# 5️⃣ Persist vector store
# --------------------------------------------------
faiss.write_index(index, str(vectorstore_dir / "faiss.index"))

with open(vectorstore_dir / "chunks.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, indent=2)

print(f"✅ Saved vector store with {index.ntotal} vectors.")
