from app.services.query_service import execute_query

sql = """
SELECT *
FROM sales
"""

df = execute_query(sql)

print(df)
