from app.services.query_service import execute_query
from app.services.report_service import (
    generate_pdf_report
)

from app.services.insight_service import (
    generate_insight
)

question = "Show all sales"

sql = "SELECT * FROM sales"

df = execute_query(sql)

insight = generate_insight(
    question,
    sql,
    df
)

pdf_path = generate_pdf_report(
    question=question,
    sql=sql,
    insight=insight,
    df=df,
    output_path="reports/final_report.pdf"
)

print(pdf_path)