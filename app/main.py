from fastapi import FastAPI
from app.api import router

app = FastAPI(title="Finance Advisor Chatbot")

app.include_router(router)

# Run with:
# uvicorn app.main:app --reload
