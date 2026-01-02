import sqlite3
from crewai.tools import BaseTool

# class DatabaseTool(BaseTool):
#     def __init__(self, db_path):
#         self.db_path = db_path

#     def query(self, sql: str):
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#         cursor.execute(sql)
#         rows = cursor.fetchall()
#         conn.close()
#         return rows

from pydantic import BaseModel, Field, model_validator

class DBQueryInput(BaseModel):
    id: str | None = Field(None)
    name: str | None = Field(None)
    email: str | None = Field(None)

    @model_validator(mode="after")
    def validate_fields(cls, values):
        if not values.id and not values.name and not values.email:
            raise ValueError("You must provide at least one of: id, name, email.")
        return values

class DatabaseTool(BaseTool):
    name: str = "database_lookup"
    description: str = "Lookup applicant records in a database using ID, name, and/or email."

    db_path: str
    table_name: str
    valid_columns: list[str]

    args_schema: type = DBQueryInput

    def _run(self, id=None, name=None, email=None):
        conditions = []
        params = []

        if id and "id" in self.valid_columns:
            conditions.append("id = ?")
            params.append(id)

        if name and "name" in self.valid_columns:
            conditions.append("LOWER(name) = LOWER(?)")
            params.append(name)

        if email and "email" in self.valid_columns:
            conditions.append("LOWER(email) = LOWER(?)")
            params.append(email)

        if not conditions:
            return "No valid lookup fields provided."

        where_clause = " AND ".join(conditions)
        sql = f"SELECT * FROM {self.table_name} WHERE {where_clause};"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(sql, params)

        row = cursor.fetchone()
        col_names = [desc[0] for desc in cursor.description]

        conn.close()

        if not row:
            return "No matching record found."

        return dict(zip(col_names, row))
