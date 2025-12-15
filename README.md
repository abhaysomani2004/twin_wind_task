# 🧠 Second Brain AI – Backend

This project contains the backend implementation of the **Second Brain AI Companion**, a system designed to ingest user information, store it semantically, and answer natural-language questions using a Retrieval-Augmented Generation (RAG) architecture.

The backend emphasizes **system design, modularity, and AI-first thinking**, aligning with real-world scalable AI systems.

---

## 🚀 Features

- PDF document ingestion and processing
- Text chunking and semantic indexing
- Vector-based retrieval using FAISS
- Intelligent question answering over ingested knowledge
- Modular architecture separating ingestion, retrieval, and reasoning
- Demo-safe fallback when external AI APIs are unavailable

---

## 🏗️ Architecture Overview

Client (Frontend / Swagger UI)
|
v
FastAPI Backend
├── Ingestion Layer (PDF, Audio)
├── Chunking & Embeddings
├── Vector Store (FAISS)
└── LLM-based Answer Generation


---

## 🧩 Technology Stack

- **Language:** Python 3.10+
- **Framework:** FastAPI
- **Vector Database:** FAISS
- **AI Integration:** OpenAI (abstracted)
- **PDF Processing:** PyPDF
- **Server:** Uvicorn

---

## 📁 Project Structure

backend/
├── app/
│ ├── main.py # FastAPI application entry
│ ├── ingestion/ # Data ingestion logic
│ │ ├── pdf.py
│ │ ├── audio.py
│ │ └── chunker.py
│ ├── retrieval/ # Retrieval-Augmented Generation logic
│ │ ├── embeddings.py
│ │ ├── vector_store.py
│ │ └── qa.py
│ └── utils/ # Helper utilities
├── requirements.txt
└── README.md


---

## ⚙️ Setup & Run Instructions

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt


(Optional) Set OpenAI API Key
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxx"


Start the Server
python -m uvicorn app.main:app


The API will be available at:

http://127.0.0.1:8000


Swagger UI (API testing):

http://127.0.0.1:8000/docs

🔌 API Endpoints
📄 Ingest PDF
POST /ingest/pdf


Uploads a PDF file, extracts text, chunks it, and indexes it semantically.

❓ Ask a Question
POST /ask?query=...


Retrieves relevant content and generates an answer based on stored knowledge.




🧪 Demo Mode Notice

Due to OpenAI API quota or cost constraints, OpenAI calls may be mocked during the demo.

Embeddings may be replaced with mock vectors

Answer generation may return a controlled response

Core system architecture remains unchanged

This ensures a stable demonstration while preserving architectural integrity.




🔐 Security & Privacy

API keys are managed using environment variables

No secrets are committed to the repository

Architecture supports future user-level data isolation




⚖️ Design Trade-offs

Focused on core RAG pipeline within limited time

Web scraping and image OCR are designed but not implemented

Authentication and multi-user support are out of scope for this prototype



🚀 Future Enhancements

Web content ingestion

Image OCR support

Streaming LLM responses

Persistent vector storage

Multi-user authentication and authorization