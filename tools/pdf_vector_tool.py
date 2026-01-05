from crewai.tools import BaseTool
from pydantic import BaseModel, Field
import numpy as np
import faiss

class PDFVectorQueryInput(BaseModel):
    query: str = Field(..., description="Query to search policy documents")
    k: int = Field(3, ge=1, description="Number of policy excerpts to return (>=1)")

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
