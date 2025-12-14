import os
import pdfplumber
import pandas as pd
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class PolicyPDFInput(BaseModel):
    pdf_file: str = Field(..., description="Full path to the PDF to extract from")
    keyword: str = Field(..., description="Keyword to search in the table, e.g., 'Overall Risk'")

class PolicyPDFTool(BaseTool):
    """
    Extract a specific value from a given PDF file.
    """
    name: str = "PDFTool"
    description: str = (
        "Extract information from policy PDFs by searching both page text and tables. "
        "Tables may contain key policy values such as 'Overall Risk' or 'Interest Rate'."
        "The PDF path MUST be one returned by list_policies."
    )
    args_schema: type = PolicyPDFInput

    def _run(self, pdf_file: str, keyword: str):
        if not os.path.exists(pdf_file):
            return {"error": f"PDF file '{pdf_file}' does not exist."}

        results = []

        with pdfplumber.open(pdf_file) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):

                # ---- TEXT SEARCH ----
                text = page.extract_text() or ""
                if keyword.lower() in text.lower():
                    results.append({
                        "page": page_num,
                        "type": "text",
                        "snippet": text[:500]  # prevent token explosion
                    })

                # ---- TABLE SEARCH ----
                tables = page.extract_tables() or []
                for table in tables:
                    if not table or len(table) < 2:
                        continue

                    df = pd.DataFrame(table[1:], columns=table[0])

                    for _, row in df.iterrows():
                        for i, cell in enumerate(row.values):
                            if keyword.lower() in str(cell).lower():
                                results.append({
                                    "page": page_num,
                                    "type": "table",
                                    "label": str(cell),
                                    "value": row.values[i + 1] if i + 1 < len(row.values) else None
                                })

        if not results:
            return {
                "result": f"No matches for '{keyword}' found in '{pdf_file}'."
            }

        return {
            "keyword": keyword,
            "matches": results
        }



    async def _arun(self, pdf_file: str, keyword: str):
        return self._run(pdf_file, keyword)
