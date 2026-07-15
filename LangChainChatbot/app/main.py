from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="LangChain Chatbot API",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcome to LangChain Chatbot API"}
