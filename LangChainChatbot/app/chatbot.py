from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from app.prompts import chat_prompt
from app.config import MODEL_NAME

llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0.7
)

output_parser = StrOutputParser()

chain = chat_prompt | llm | output_parser


def get_response(question: str):
    try:
        return chain.invoke({"question": question})
    except Exception as e:
        return f"Error: {str(e)}"