from app.utils.validators import validate_sql

safe_sql = """
SELECT SUM(revenue)
FROM sales
"""

print(validate_sql(safe_sql))

dangerous_sql = """
DROP TABLE sales
"""

print(validate_sql(dangerous_sql))