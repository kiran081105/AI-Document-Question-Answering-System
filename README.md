# AI Document Question Answering System (RAG)

An AI-powered **Document Question Answering System** that allows users to upload PDF documents and ask questions about their contents using **Retrieval-Augmented Generation (RAG)**.

The system extracts text from uploaded documents, splits it into meaningful chunks, generates vector embeddings, stores them in a FAISS vector database, retrieves the most relevant information for a user's question, and generates an AI-powered answer with relevant sources.

---

## 🚀 Features

* 📄 Upload PDF documents
* 📚 Support for multiple documents
* 🔍 Semantic search across uploaded documents
* 🧩 Intelligent document chunking
* 🧠 Vector embeddings for document content
* ⚡ FAISS-based vector similarity search
* 🤖 Retrieval-Augmented Generation (RAG)
* 💬 Natural-language question answering
* 📌 Source references for generated answers
* 🌐 FastAPI backend
* ⚛️ React frontend
* 🔐 Environment-variable based configuration
* 🗂️ Persistent document and vector storage

---

## 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │    React Frontend   │
                    │      (Vite)         │
                    └──────────┬──────────┘
                               │
                               │ HTTP Requests
                               ▼
                    ┌─────────────────────┐
                    │    FastAPI Backend  │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        PDF Upload       Document Processing   RAG Query
              │                │                │
              ▼                ▼                ▼
       ┌────────────┐   ┌──────────────┐  ┌──────────────┐
       │ PDF Parser │   │ Text Chunking │  │ Query Embed  │
       └────────────┘   └──────┬───────┘  └──────┬───────┘
                               │                  │
                               ▼                  ▼
                       ┌──────────────┐   ┌──────────────┐
                       │  Embeddings  │   │ FAISS Search │
                       └──────┬───────┘   └──────┬───────┘
                              │                  │
                              ▼                  ▼
                       ┌────────────────────────────┐
                       │       Vector Store         │
                       │           FAISS            │
                       └─────────────┬──────────────┘
                                     │
                                     ▼
                              Relevant Chunks
                                     │
                                     ▼
                              ┌──────────────┐
                              │   LLM / GPT   │
                              └──────┬───────┘
                                     │
                                     ▼
                              Answer + Sources
```

---

## 🔄 RAG Pipeline

The application follows the following pipeline:

### 1. Document Upload

The user uploads a PDF through the React frontend.

```text
PDF → FastAPI → Upload Storage
```

### 2. Text Extraction

Text is extracted from the PDF using PyMuPDF.

```text
PDF
 ↓
Text Extraction
 ↓
Raw Document Text
```

### 3. Text Chunking

Large documents are divided into smaller chunks so that relevant sections can be efficiently retrieved.

```text
Document
 ↓
Text Chunks
 ↓
Chunk Metadata
```

### 4. Embedding Generation

Each chunk is converted into a numerical vector representation.

```text
Text Chunk
 ↓
Embedding Model
 ↓
Vector
```

### 5. Vector Storage

The generated vectors are stored in a FAISS vector database.

```text
Embeddings
 ↓
FAISS Index
 ↓
Vector Store
```

### 6. Question Processing

When the user asks a question, the question is converted into an embedding.

```text
User Question
 ↓
Query Embedding
```

### 7. Similarity Search

FAISS searches for the most semantically similar document chunks.

```text
Query Vector
      ↓
FAISS Similarity Search
      ↓
Relevant Chunks
```

### 8. Answer Generation

The retrieved chunks are provided as context to the language model.

```text
Question
   +
Retrieved Context
   ↓
LLM
   ↓
Generated Answer
```

### 9. Source Attribution

The system returns the answer along with the document/source information used to generate the response.

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* Uvicorn
* LangChain
* PyMuPDF
* FAISS
* Pydantic
* python-dotenv

### Frontend

* React
* Vite
* JavaScript
* HTML
* CSS

### AI / RAG

* Large Language Model
* Text Embeddings
* Retrieval-Augmented Generation
* Vector Similarity Search
* FAISS Vector Database

---

## 📁 Project Structure

```text
AI-Document-QA/
│
├── backend/
│   │
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── services/
│   │   │   ├── pdf_service.py
│   │   │   ├── chunk_service.py
│   │   │   ├── embedding_service.py
│   │   │   ├── vector_service.py
│   │   │   └── rag_service.py
│   │   │
│   │   └── ...
│   │
│   ├── uploads/
│   ├── vector_store/
│   ├── .env
│   └── requirements.txt
│
├── frontend/
│   │
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── ...
│   │
│   ├── package.json
│   └── ...
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### Prerequisites

Make sure the following are installed:

* Python 3.11+
* Node.js 18+
* npm
* Git

---

## 1. Clone the Repository

```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPOSITORY>.git
cd <YOUR_REPOSITORY>
```

---

# Backend Setup

## 2. Create Virtual Environment

Navigate to the backend:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file inside the `backend` directory:

```env
UPLOAD_FOLDER=uploads
```

Additional AI service configuration can be added later through environment variables.

**Do not commit `.env` to GitHub.**

---

## 5. Start the Backend

From the project directory:

```bash
uvicorn backend.app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

# Frontend Setup

## 6. Install Frontend Dependencies

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

---

## 7. Start React Frontend

```bash
npm run dev
```

The frontend will normally be available at:

```text
http://localhost:5173
```

---

# 🧪 How to Use

### Step 1 — Upload a PDF

Upload one or more PDF documents through the web interface.

### Step 2 — Document Processing

The backend:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embedding Generation
 ↓
FAISS Storage
```

### Step 3 — Ask a Question

Enter a natural-language question related to the uploaded documents.

Example:

```text
What are the main objectives discussed in the document?
```

### Step 4 — Retrieve Relevant Information

The system searches the FAISS vector database for the most relevant chunks.

### Step 5 — Generate Answer

The retrieved context is passed to the language model.

### Step 6 — View Sources

The application displays the answer along with relevant document/source information.

---

# 🔌 API Endpoints

## Upload Document

```http
POST /upload
```

Uploads and processes a PDF document.

### Request

```text
multipart/form-data
```

### Response

Returns information about the uploaded document and its processing status.

---

## Ask a Question

The RAG query endpoint accepts a question and retrieves relevant document context before generating an answer.

Example request:

```json
{
    "question": "What is the main topic of the document?"
}
```

Example response:

```json
{
    "answer": "The document mainly discusses...",
    "sources": [
        {
            "filename": "example.pdf"
        }
    ]
}
```

> Endpoint names and response fields may change as the project evolves.

---

# 🧠 Why RAG?

Traditional LLM applications rely only on the information learned during model training.

RAG allows the model to use **external documents as context**.

Instead of:

```text
Question → LLM → Answer
```

this project uses:

```text
Question
   ↓
Query Embedding
   ↓
Vector Search
   ↓
Relevant Document Chunks
   ↓
LLM + Retrieved Context
   ↓
Answer + Sources
```

This helps the system answer questions based on the user's own documents rather than relying entirely on the model's pretrained knowledge.

---

# 📊 Vector Database

This project uses **FAISS (Facebook AI Similarity Search)** for efficient vector similarity search.

The vector store contains:

```text
index.faiss
metadata.json
```

`index.faiss` stores the vector index, while `metadata.json` maintains information associated with the stored chunks.

---

# 🔐 Security

Sensitive configuration is stored using environment variables.

The following files/directories should not be committed:

```text
.env
venv/
__pycache__/
*.pyc
backend/uploads/*
backend/vector_store/*
```

Example `.gitignore`:

```gitignore
venv/
__pycache__/
*.pyc

.env

backend/uploads/*
backend/vector_store/*

!.gitkeep
```

---

# 🚧 Current Status

### Completed

* [x] FastAPI backend setup
* [x] PDF upload
* [x] PDF text extraction
* [x] Document chunking
* [x] Embedding generation
* [x] FAISS vector store
* [x] Document retrieval
* [x] RAG pipeline
* [x] Answer generation
* [x] Source retrieval
* [x] React frontend
* [x] Frontend-backend integration
* [x] Multiple PDF support

### Future Improvements

* [ ] Improve retrieval relevance
* [ ] Add hybrid search
* [ ] Add reranking
* [ ] Improve source attribution
* [ ] Add document management
* [ ] Add user authentication
* [ ] Add conversation history
* [ ] Add streaming responses
* [ ] Deploy to Azure
* [ ] Add Azure Blob Storage
* [ ] Add Azure AI Search
* [ ] Add monitoring and logging

---

# ☁️ Future Azure Architecture

The application can be extended into a cloud-native architecture using Azure:

```text
                 React Frontend
                       │
                       ▼
                Azure App Service
                       │
                       ▼
                 FastAPI Backend
                       │
          ┌────────────┼────────────┐
          │            │            │
          ▼            ▼            ▼
    Blob Storage   Azure AI Search  Azure OpenAI
          │            │            │
          └────────────┼────────────┘
                       ▼
                 RAG Application
```

This allows the project to move from local FAISS-based retrieval toward a scalable cloud architecture.

---

# 🎯 Learning Objectives

This project demonstrates practical experience with:

* Retrieval-Augmented Generation
* Large Language Models
* Vector databases
* Semantic search
* Embeddings
* Document processing
* REST APIs
* FastAPI
* React
* Python backend development
* AI application architecture
* Cloud deployment concepts

---

# 👨‍💻 Author

**Kiran D**

B.Tech – Computer Science and Business Systems

Rajalakshmi Institute of Technology, Chennai

---

## ⭐ Future Vision

The goal of this project is to evolve into a production-ready **AI document intelligence platform** capable of securely processing large collections of documents and providing accurate, context-aware answers with transparent source attribution.

---

## 📄 License

This project is intended for educational and portfolio purposes.
