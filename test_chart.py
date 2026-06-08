from app.services.query_service import execute_query
from app.services.chart_service import create_chart

sql = """
SELECT
    product_id,
    SUM(revenue) AS revenue
FROM sales
GROUP BY product_id
"""

df = execute_query(sql)

chart = create_chart(df)

print(type(chart))