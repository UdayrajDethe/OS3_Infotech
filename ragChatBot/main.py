from collections import defaultdict
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pydantic import BaseModel
from pypdf import PdfReader

app = FastAPI(title="RAG Chatbot")

upload_folder = Path("data/uploads")
database_folder = Path("data/vector_store")
upload_folder.mkdir(parents=True, exist_ok=True)
database_folder.mkdir(parents=True, exist_ok=True)

embeddings = OllamaEmbeddings(model="nomic-embed-text")
database = Chroma(
    collection_name="documents",
    embedding_function=embeddings,
    persist_directory=str(database_folder),
)
model = ChatOllama(model="llama3:latest", temperature=0.2)
splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)
chat_history = defaultdict(list)


class Question(BaseModel):
    question: str
    session_id: str = "default"


def read_file(file_path: Path, file_name: str):
    if file_path.suffix.lower() == ".txt":
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        return [Document(page_content=text, metadata={"file_name": file_name, "page": None})]

    reader = PdfReader(str(file_path))
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append(Document(page_content=text, metadata={"file_name": file_name, "page": page_number}))
    return pages


def save_document(file_path: Path, file_name: str):
    pages = read_file(file_path, file_name)
    chunks = splitter.split_documents(pages)
    for chunk_number, chunk in enumerate(chunks, start=1):
        chunk.metadata["chunk"] = chunk_number
    if chunks:
        database.add_documents(chunks)
    return len(chunks)


def find_documents(question: str):
    results = database.similarity_search_with_relevance_scores(question, k=4)
    return [
        {
            "text": document.page_content,
            "file_name": document.metadata.get("file_name", "Unknown file"),
            "page": document.metadata.get("page"),
            "chunk": document.metadata.get("chunk", 0),
            "score": round(float(score), 2),
        }
        for document, score in results
        if score > 0
    ]


def answer_question(question: str, session_id: str):
    documents = find_documents(question)
    if not documents:
        return "I cannot find this answer in the uploaded documents.", []

    context = "\n\n".join(document["text"] for document in documents)
    old_messages = chat_history[session_id][-6:]
    history = "\n".join(f"{person}: {message}" for person, message in old_messages)
    prompt = f"Use only the document text below to answer the question. If the answer is missing, say you cannot find it.\n\nDocument text:\n{context}\n\nPrevious chat:\n{history}\n\nQuestion: {question}"
    answer = model.invoke(prompt).content
    chat_history[session_id].append(("User", question))
    chat_history[session_id].append(("Assistant", answer))
    return answer, documents


@app.get("/")
def home():
    return {"message": "RAG Chatbot is running"}


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    name = Path(file.filename or "").name
    if Path(name).suffix.lower() not in {".pdf", ".txt"}:
        raise HTTPException(status_code=400, detail="Upload only PDF or TXT files")

    file_path = upload_folder / f"{uuid4().hex}{Path(name).suffix.lower()}"
    file_path.write_bytes(await file.read())
    try:
        chunks = save_document(file_path, name)
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    return {"message": "Document added", "file_name": name, "chunks": chunks}


@app.post("/chat")
def chat(data: Question):
    try:
        answer, sources = answer_question(data.question, data.session_id)
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error)) from error
    return {"answer": answer, "sources": sources}


@app.delete("/chat/{session_id}")
def clear_chat(session_id: str):
    chat_history.pop(session_id, None)
    return {"message": "Chat history cleared"}
