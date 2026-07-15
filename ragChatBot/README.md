# Retrieval-Augmented Generation Chatbot

## Objective

The purpose of this project is to build a chatbot that answers questions from uploaded documents. Instead of giving a general answer, the chatbot searches the document content first and then answers using the most relevant information.

The project uses Ollama locally. `llama3:latest` generates the final answer and `nomic-embed-text` creates embeddings for document search.

## Features

- Upload PDF and TXT files
- Extract text from uploaded documents
- Split text into smaller chunks
- Store chunk embeddings in ChromaDB
- Retrieve relevant chunks for every question
- Generate an answer using Ollama `llama3:latest`
- Keep previous chat messages for the same session
- Return source file name, page number, chunk number, and similarity score

## Technologies Used

- Python
- FastAPI
- LangChain
- ChromaDB
- Ollama
- Llama 3
- PyPDF

## Project Structure

```text
ragChatBot/
│   main.py
│   requirements.txt
│   README.md
├── documents/
│   └── sample.txt
└── data/
    ├── uploads/
    └── vector_store/
```

`main.py` contains the complete application. The `data` folder is created automatically when the project runs. Uploaded documents are saved in `data/uploads`, and ChromaDB stores vectors in `data/vector_store`.

## Installation and Running

Open PowerShell inside the project folder.

```powershell
cd "D:\2024\Project\OS3 infotech\ragChatBot"
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Install Ollama and make sure it is running. Download the required models.

```powershell
ollama pull llama3:latest
ollama pull nomic-embed-text
```

Start the FastAPI server.

```powershell
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` in the browser.

## Retrieval Strategy

When a file is uploaded, the application reads the text. A TXT file is read as one document. A PDF file is read page by page so the page number can be shown in the answer source.

The text is divided into chunks of 900 characters. Every new chunk overlaps the previous chunk by 150 characters. This overlap helps avoid losing information at the point where a chunk is divided.

The `nomic-embed-text` model turns every text chunk into an embedding. An embedding is a list of numbers that represents the meaning of text. ChromaDB stores these embeddings locally.

When the user asks a question, the question is converted into an embedding. ChromaDB searches for the four closest chunks. These chunks are sent to `llama3:latest` along with the question. The prompt tells the model to answer only from the retrieved document content. If the answer is not found, the chatbot says that it cannot find the answer in the uploaded documents.

The last three question-answer pairs are saved for each session. This helps the chatbot understand simple follow-up questions.

## API Endpoints

### Upload a document

Use `POST /upload` and upload one PDF or TXT file in the `file` field.

Example response:

```json
{
  "message": "Document added",
  "file_name": "sample.txt",
  "chunks": 1
}
```

### Ask a question

Use `POST /chat` with this JSON body:

```json
{
  "question": "When is the project submission deadline?",
  "session_id": "student-1"
}
```

Example output after uploading `documents/sample.txt`:

```json
{
  "answer": "The project submission deadline is 20 August.",
  "sources": [
    {
      "file_name": "sample.txt",
      "page": null,
      "chunk": 1,
      "score": 0.91
    }
  ]
}
```

### Clear chat memory

Use `DELETE /chat/{session_id}` to remove the saved messages for one session.

Example:

```text
DELETE /chat/student-1
```
