from crewai.tools import BaseTool
from pydantic import BaseModel, Field, model_validator
import pandas as pd

class CSVQueryInput(BaseModel):
    id: str | None = Field(None)
    name: str | None = Field(None)
    email: str | None = Field(None)

    @model_validator(mode="after")
    def validate_fields(cls, values):
        # Make sure at least one field is provided
        if not values.id and not values.name and not values.email:
            raise ValueError("You must provide at least one of: id, name, email.")
        return values


class CSVTool(BaseTool):
    name: str = "csv_lookup"
    description: str = "Search CSV by ID, Name, and/or Email. Match all provided fields."

    csv_path: str
    valid_columns: list[str]  # Columns allowed for lookup

    args_schema: type = CSVQueryInput

    def _run(self, id=None, name=None, email=None):
        df = pd.read_csv(self.csv_path)

        # Normalize column names
        df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

        # Build filter
        mask = pd.Series([True] * len(df))
        if id:
            if "id" not in df.columns:
                return "CSV does not support lookup by ID."
            mask &= df["id"].astype(str) == str(id)
        if name:
            if "name" not in df.columns:
                return "CSV does not support lookup by name."
            mask &= df["name"].str.lower() == name.lower()
        if email:
            if "email" not in df.columns:
                return "CSV does not support lookup by email."
            mask &= df["email"].str.lower() == email.lower()

        result = df[mask]
        if result.empty:
            return "No matching record found."

        return result.to_dict(orient="records")[0]