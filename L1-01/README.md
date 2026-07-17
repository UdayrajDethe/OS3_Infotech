# LangChain Chatbot

## Project Description

This is a simple AI Chatbot built using FastAPI, LangChain and Ollama (Llama 3).

The chatbot accepts user questions through a REST API and generates responses using the Llama 3 language model running locally with Ollama.

The project is developed using a modular folder structure so that the code is clean and easy to understand.



## Technologies Used

- Python
- FastAPI
- LangChain
- Ollama
- Llama 3
- Uvicorn
- Pydantic
- python-dotenv

## Project Structure

```txt
LangChainChatbot(L1-01)
│
├── app
│   ├── main.py
│   ├── chatbot.py
│   ├── config.py
│   ├── prompts.py
│   ├── memory.py
│   ├── models.py
│   ├── routes.py
│   └── __init__.py
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

## Features

AI Chatbot using LangChain
FastAPI REST API
Prompt Template
Ollama (Llama 3) Integration
Environment Configuration
Error Handling
Swagger API Documentation
Simple and Modular Project Structure

## Installation
### Step 1
Create a virtual environment
python -m venv venv

### Step 2
Activate the virtual environment

Windows
venv\Scripts\activate

### Step 3
Install all required packages
pip install -r requirements.txt

### Step 4
Install Ollama from:

https://ollama.com/download

Download the Llama 3 model
ollama pull llama3
Start Ollama
ollama serve

### Step 5

Run the FastAPI application

uvicorn app.main:app --reload

## API Documentation

After running the project, open the following URL in your browser:

http://127.0.0.1:8000/docs

You can test the chatbot API directly from the Swagger documentation.

**API Example**

Request

{
"question": "What is Artificial Intelligence?"
}

Response

{
"answer": "Artificial Intelligence is a branch of computer science that enables machines to perform tasks that normally require human intelligence."
}

Project Workflow

```txt
User
↓
FastAPI
↓
LangChain
↓
Ollama (Llama 3)
↓
Response
```

## Future Improvements

Conversation Memory
Retrieval-Augmented Generation (RAG)
PDF Chat
User Authentication
Database Support

We Implement this feature in next task L2-01

**Author**
**Udayraj Dethe**