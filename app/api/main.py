from fastapi import FastAPI
from pydantic import BaseModel

from app.services.chart_service import create_chart

from app.services.sql_service import generate_sql
from app.services.query_service import execute_query
from app.services.insight_service import generate_insight

app = FastAPI(
    title="AI BI Analyst",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "AI BI Analyst API Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask")
def ask_question(request: QuestionRequest):

    sql = generate_sql(request.question)

    result_df = execute_query(sql)

    chart_json = create_chart(result_df)
    
    insight = generate_insight(
        request.question,
        sql,
        result_df
    )

    return {
    "question": request.question,
    "sql": sql,
    "rows": result_df.to_dict(
        orient="records"
    ),
    "insight": insight,
    "chart": chart_json
}