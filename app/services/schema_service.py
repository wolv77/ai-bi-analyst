from sqlalchemy import inspect
from app.core.db import engine


def get_database_schema() -> str:
    """
    Extract schema dynamically from SQLite database.
    """

    inspector = inspect(engine)

    schema_text = ""

    for table_name in inspector.get_table_names():

        schema_text += f"\nTable: {table_name}\nColumns:\n"

        columns = inspector.get_columns(table_name)

        for col in columns:
            col_name = col["name"]
            col_type = str(col["type"])

            schema_text += f"- {col_name} ({col_type})\n"

    return schema_text