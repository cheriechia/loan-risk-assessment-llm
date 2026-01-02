from crewai.tools import BaseTool
from pydantic import BaseModel, Field
import numpy as np
import faiss

class PDFVectorQueryInput(BaseModel):
    query: str = Field(..., description="Query to search policy documents")
    k: int = Field(3, ge=1, description="Number of policy excerpts to return (>=1)")


# class PDFVectorTool(BaseTool):
#     name: str = "pdf_vector_lookup"
#     description: str = (
#         "Retrieve relevant policy document excerpts based on a user query. "
#         "Uses a FAISS vector store with embeddings for semantic search."
#     )

#     vector_index: faiss.Index  # The FAISS index
#     chunks: list[str]          # List of text chunks matching the vectors
#     embeddings_model: object   # Mistral/other embedding client

#     args_schema: type = PDFVectorQueryInput

#     def _run(self, query: str, k: int = 3):
#         # 1️⃣ Compute embedding for query
#         query_embedding = np.array(
#             self.embeddings_model.embeddings.create(model="mistral-embed", inputs=[query]).data[0].embedding
#         ).astype("float32")

#         # 2️⃣ Search FAISS index
#         D, I = self.vector_index.search(query_embedding.reshape(1, -1), k)

#         # 3️⃣ Retrieve top-k chunks
#         results = []
#         for idx in I[0]:
#             if idx < len(self.chunks):
#                 results.append(self.chunks[idx])

#         return results

class PDFVectorTool(BaseTool):
    name: str = "pdf_vector_lookup"
    description: str = (
        "Retrieve relevant policy document excerpts based on a user query "
        "using semantic similarity search."
    )

    vector_index: faiss.Index
    documents: list  # dicts with metadata
    embeddings_model: object

    args_schema: type = PDFVectorQueryInput

    def _run(self, query: str, k: int = 3):
        query_vec = np.array(
            self.embeddings_model.embeddings.create(
                model="mistral-embed", inputs=[query]
            ).data[0].embedding
        ).astype("float32")

        _, indices = self.vector_index.search(query_vec.reshape(1, -1), k * 5) # widen search window

        results = []
        for idx in indices[0]:
            if idx < len(self.documents):
                results.append(self.documents[idx])

        return results

        return [
            self.documents[idx]
            for idx in indices[0]
            if idx < len(self.documents)
        ]


# class PDFVectorTool(BaseTool):
#     name: str = "pdf_policy_lookup"
#     description: str = (
#         "Search bank policy documents using semantic similarity. "
#         "Returns relevant policy excerpts, prioritizing the latest policy versions."
#     )

#     vector_index: faiss.Index
#     documents: list  # list of dicts from chunks.json
#     embeddings_model: object

#     args_schema: type = PDFVectorQueryInput

#     def _run(self, query: str, k: int = 3):
#         # 1️⃣ Embed query
#         resp = self.embeddings_model.embeddings.create(
#             model="mistral-embed",
#             inputs=[query]
#         )
#         query_vec = np.array(resp.data[0].embedding).astype("float32")

#         # 2️⃣ Search FAISS
#         distances, indices = self.vector_index.search(query_vec.reshape(1, -1), k * 3)

#         # 3️⃣ Prefer latest policy chunks
#         latest_results = []
#         fallback_results = []

#         for idx in indices[0]:
#             if idx >= len(self.documents):
#                 continue

#             doc = self.documents[idx]

#             entry = {
#                 "policy_name": doc["policy_name"],
#                 "version": doc["version"],
#                 "effective_date": doc["effective_date"],
#                 "source_file": doc["source_file"],
#                 "page": doc["page"],
#                 "is_latest": doc["is_latest"],
#                 "text": doc["text"]
#             }

#             if doc.get("is_latest", False):
#                 latest_results.append(entry)
#             else:
#                 fallback_results.append(entry)

#         # 4️⃣ Decide which results to return
#         results = latest_results[:k] if latest_results else fallback_results[:k]

#         if not results:
#             return "No relevant policy information found."

#         return results
