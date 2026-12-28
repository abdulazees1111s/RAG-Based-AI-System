# RAG-Based AI Knowledge Assistant

A **Retrieval-Augmented Generation (RAG)** system built with FastAPI that answers questions using **your own data** instead of relying solely on generic LLM knowledge.

---

## Overview

This project implements a document-based question answering system where:

* Documents are ingested and converted into embeddings
* Stored in a vector database (FAISS)
* Retrieved based on user query
* Passed to an LLM for **context-aware, grounded answers**
* **Middleware**: `TimeMiddleware` measures request timing (`X-Process-Time`) and can be paired with request-scoped tracing

The system avoids hallucination by answering **only from provided data**.

---

## Features

* Retrieval-Augmented Generation (RAG)
* Semantic search using embeddings
* FAISS vector database for fast retrieval
* FastAPI backend with REST endpoints (`/` and `/ask`)
* Environment-based configuration (`.env`)
* Support for OpenRouter LLM providers
* Strict context-based answers with source references
* Request timing middleware (`X-Process-Time`)

---

## Tech Stack

| Component | Technology |
| :--- | :--- |
| Backend | FastAPI + Uvicorn |
| Vector DB | FAISS (`vectorstore/`) |
| Embeddings | `sentence-transformers` / HuggingFaceEmbeddings |
| LLM | OpenRouter API |
| Language | Python |

---

## Repository Structure

```text
RAG-Based-AI-System/
├── README.md
└── backend/
    ├── README.md
    ├── app.py
    ├── ingest.py
    ├── query.py
    ├── llm.py
    ├── middleware.py
    ├── requirements.txt
    └── data/
        └── sample.txt
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/abdulazees1111s/RAG-Based-AI-System.git
cd RAG-Based-AI-System/backend
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Intel macOS (`x86_64`) note:** PyTorch wheels on Intel macOS top out at `2.2.2`. If `transformers` or `sentence-transformers` hits a NumPy 2.x / PyTorch mismatch (`NameError: name 'nn' is not defined`), align versions in `.venv`:
>
> ```bash
> pip install --force-reinstall "numpy<2" "torch==2.2.2" "transformers<4.48" "sentence-transformers<3.4"
> ```

### 4. Configure environment variables

Create `backend/.env`:

```env
LLM_PROVIDER=openrouter
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=meta-llama/llama-3-8b-instruct

# Optional: Langfuse observability
LANGFUSE_PUBLIC_KEY=
LANGFUSE_SECRET_KEY=
LANGFUSE_HOST=https://cloud.langfuse.com
```

### 5. Add your data

Edit:

```text
backend/data/sample.txt
```

### 6. Run ingestion

```bash
python ingest.py
```

This creates the local `backend/vectorstore/` FAISS index.

### 7. Start the API

```bash
python -m uvicorn app:app --reload
```

### 8. Open API Docs

```text
http://127.0.0.1:8000/docs
```

---

## Example Usage

### Query:

```text
GET /ask?question=What%20is%20a%20stack?
```

### Response:

```json
{
  "answer": "A stack is a LIFO (Last In First Out) data structure."
}
```

---

## Important Behavior

* The system answers **only from provided data**
* If answer is not found:

```json
{
  "answer": "Not found in provided context."
}
```

This ensures **no hallucination**.

---

## How It Works

1. Documents are loaded from `backend/data/sample.txt` and split into chunks
2. Each chunk is converted into embeddings
3. Stored in FAISS vector database (`backend/vectorstore/`)
4. User query is embedded and matched
5. Relevant chunks are retrieved
6. LLM generates answer using retrieved context

---

## Middleware & Observability Updates

`backend/middleware.py` wraps requests with `TimeMiddleware` and sets `X-Process-Time`. To add stage-level RAG metrics:

1. Open `backend/middleware.py` to attach a request ID / outer trace in `try/finally`.
2. Record retrieval timing around `db.similarity_search(...)` in `backend/query.py`.
3. Record LLM latency and `usage` tokens (`prompt_tokens`, `completion_tokens`, `total_tokens`) in `backend/llm.py`.
4. Verify with `GET /ask` and check response headers + logs/traces before committing.

---

## Future Enhancements

* AI Interview System (MCQ + coding questions)
* Answer evaluation and scoring
* Multi-document support
* PDF and file upload support
* Frontend UI (chat interface)
* Deployment on cloud (Render / Vercel)

---

## Key Learning Outcomes

* RAG architecture implementation
* Vector databases and semantic search
* LLM integration with external APIs
* Backend API development using FastAPI
* Secure configuration using environment variables

---

## Author

**Abdul Azees**  
Full-stack Developer | AI Enthusiast

---

## If you like this project

Give it a star ⭐ on GitHub!
