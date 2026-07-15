# AI Chatbot Project

This is a simple end-to-end AI chatbot project made for learning and assignment submission.
It uses a FastAPI backend, a small browser UI, local knowledge files, and Llama 2 through Ollama.

## Project Idea

The user types a message in the browser.
The backend reads the message, checks the local knowledge base, sends the prompt to Llama 2, and shows the reply on the page.

## Main Features

- Simple and clean chatbot UI
- FastAPI backend
- Local retrieval from Markdown files
- Llama 2 response using Ollama
- Fallback reply if the model is not available

## Project Structure

```text
EndToEndAIApp/
|-- app/
|   |-- main.py
|   |-- models.py
|   |-- services/
|   |   |-- llm.py
|   |   `-- retrieval.py
|   |-- templates/
|        `-- index.html
|   
|-- data/
|   `-- knowledge_base/
|-- scripts/
|-- tests/
|-- requirements.txt
`-- README.md
```

## Architecture Diagram

```mermaid
flowchart LR
    User[User in Browser] --> UI[Chatbot Page]
    UI --> API[FastAPI Backend]
    API --> KB[Local Knowledge Base]
    API --> Ollama[Llama 2 via Ollama]
    Ollama --> API
    API --> UI
```

## How It Works

1. The user opens the chatbot page.
2. The user types a message and clicks `Send`.
3. The backend receives the message.
4. The backend searches the local knowledge files.
5. The backend sends the prompt to Llama 2 through Ollama.
6. The chatbot answer appears on the same page.

## Requirements

- Python 3.13
- Ollama
- Llama 2 model

## Setup

### 1. Create and activate the virtual environment

```powershell
cd "D:\2024\Project\OS3 infotech\EndToEndAIApp"
py -3.13 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### 2. Start Ollama

Open a new terminal and run:

```powershell
ollama serve
```

### 3. Pull the Llama 2 model

Run this once:

```powershell
ollama pull llama2
```

### 4. Start the chatbot

```powershell
uvicorn app.main:app --reload
```

### 5. Open the website

Go to:

```text
http://127.0.0.1:8000
```

## Example Use

Type something like:

```text
Hello, what is this project about?
```

The chatbot will reply with a simple answer.

## API Endpoints

- `GET /` - chatbot page
- `GET /api/health` - health check
- `POST /api/chat` - chatbot response API

## Knowledge Base

The app reads simple Markdown files from `data/knowledge_base/`.
These files give the chatbot some local project context.

## Important Notes

- If `llama2` is not installed, the app will still work, but it will use a fallback reply.
- If the page does not update, make sure you are using `http://127.0.0.1:8000` and not another port.
- If Ollama is not running, start it first with `ollama serve`.

## New Assignments

1. Add login for users.
2. Save chat history in a database.
3. Add vector search instead of simple text matching.
4. Add file upload for new knowledge files.
5. Make the chatbot support more advanced prompts.
6. Add a dark mode for the UI.

## Short Explanation for Viva

This project is a chatbot application with a FastAPI backend and a simple browser frontend.
It uses local files for retrieval and Llama 2 for generating answers.
The design is kept simple so it is easy for a student to explain.

