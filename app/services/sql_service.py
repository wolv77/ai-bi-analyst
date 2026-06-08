from app.services.llm_service import ask_llm
from app.services.schema_service import get_database_schema


def generate_sql(question: str) -> str:

    schema = get_database_schema()

    prompt = f"""
You are an expert SQLite SQL generator.

Database Schema:
{schema}

Rules:
1. Return SQL only.
2. SQLite syntax only.
3. SELECT statements only.
4. No markdown.
5. No explanation.
6. No comments.

Question:
{question}
"""

    return ask_llm(prompt).strip()