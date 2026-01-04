import sqlite3
from crewai.tools import BaseTool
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

    # def _run(self, id=None, name=None, email=None):
    #     conditions = []
    #     params = []

    #     if id and "id" in self.valid_columns:
    #         conditions.append("id = ?")
    #         params.append(id)

    #     if name and "name" in self.valid_columns:
    #         conditions.append("LOWER(name) = LOWER(?)")
    #         params.append(name)

    #     if email and "email" in self.valid_columns:
    #         conditions.append("LOWER(email) = LOWER(?)")
    #         params.append(email)

    #     if not conditions:
    #         return "No valid lookup fields provided."

    #     where_clause = " AND ".join(conditions)
    #     sql = f"SELECT * FROM {self.table_name} WHERE {where_clause};"

    #     conn = sqlite3.connect(self.db_path)
    #     cursor = conn.cursor()
    #     cursor.execute(sql, params)

    #     row = cursor.fetchone()
    #     col_names = [desc[0] for desc in cursor.description]

    #     conn.close()

    #     if not row:
    #         return "No matching record found."

    #     return dict(zip(col_names, row))
    
    def _run(self, id=None, name=None, email=None):
        conditions = []
        params = []

        # Check for 1 candidate
        if isinstance(id, list) or isinstance(name, list):
            return {
                "status": "error",
                "message": "Multiple candidates provided. Tool accepts single record only."
            }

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
            return {
                "status": "error",
                "message": "No valid lookup fields provided."
            }

        where_clause = " AND ".join(conditions)
        sql = f"SELECT * FROM {self.table_name} WHERE {where_clause};"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(sql, params)

        row = cursor.fetchone()
        col_names = [desc[0] for desc in cursor.description]

        # ✅ Exact match
        if row:
            conn.close()
            return {
                "status": "ok",
                "match_type": "exact",
                "data": dict(zip(col_names, row))
            }

        # ❌ No exact match → try closest match
        # (simple fallback: search by ANY one field)
        fallback_conditions = []
        fallback_params = []

        if name and "name" in self.valid_columns:
            fallback_conditions.append("LOWER(name) LIKE LOWER(?)")
            fallback_params.append(f"%{name}%")

        if email and "email" in self.valid_columns:
            fallback_conditions.append("LOWER(email) LIKE LOWER(?)")
            fallback_params.append(f"%{email}%")

        if fallback_conditions:
            fallback_where = " OR ".join(fallback_conditions)
            fallback_sql = f"SELECT * FROM {self.table_name} WHERE {fallback_where} LIMIT 3;"
            cursor.execute(fallback_sql, fallback_params)
            rows = cursor.fetchall()

            if rows:
                suggestions = [
                    dict(zip(col_names, r)) for r in rows
                ]
                conn.close()
                return {
                    "status": "warning",
                    "match_type": "partial",
                    "message": "No exact match found. Did you mean one of these?",
                    "suggestions": suggestions
                }

        conn.close()

        # ❌ No match at all
        return {
            "status": "error",
            "match_type": "none",
            "message": "Applicant not found.",
            "suggestions": []
        }

    