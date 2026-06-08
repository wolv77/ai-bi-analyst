from app.services.query_service import execute_query

safe_sql = """
SELECT *
FROM sales
"""

result = execute_query(safe_sql)

print(result)