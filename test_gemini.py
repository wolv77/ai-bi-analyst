from app.services.llm_service import ask_llm

response = ask_llm(
    "What is Business Intelligence? Answer in one short paragraph."
)

print(response)