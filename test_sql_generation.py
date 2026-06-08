from app.services.sql_service import generate_sql

question = "What is the total revenue?"

sql = generate_sql(question)

print(sql)