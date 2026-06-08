import pandas as pd

from app.services.llm_service import ask_llm


def generate_insight(
    question: str,
    sql: str,
    df: pd.DataFrame
) -> str:

    data_preview = df.head(20).to_string()

    prompt = f"""
You are a senior Business Intelligence Analyst.


Question:
{question}

SQL:
{sql}

Query Result:
{data_preview}

Write a short business insight.

Rules:
- Maximum 5 lines.
- Business language.
- Clear and concise.
- Mention important findings.
- Return plain text only.
- No markdown.
- No bullet points.
"""

    return ask_llm(prompt)