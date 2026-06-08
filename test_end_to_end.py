from app.services.sql_service import generate_sql
from app.services.query_service import execute_query

question = "What is the total revenue?"

sql = generate_sql(question)

print("\nGenerated SQL:")
print(sql)

result = execute_query(sql)

print("\nResult:")
print(result)