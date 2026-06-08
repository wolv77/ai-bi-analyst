from app.services.sql_service import generate_sql
from app.services.query_service import execute_query
from app.services.insight_service import generate_insight

question = "What is the total revenue?"

sql = generate_sql(question)

df = execute_query(sql)

insight = generate_insight(
    question,
    sql,
    df
)

print(insight)