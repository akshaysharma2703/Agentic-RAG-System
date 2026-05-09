# Architecture Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                     (http://localhost:3000)                      │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ HTTP/REST API
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                    NEXT.JS FRONTEND                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Upload     │  │    Query     │  │   Results    │         │
│  │   Section    │  │   Section    │  │   Section    │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ POST /upload, POST /query
                            │
┌───────────────────────────▼─────────────────────────────────────┐
│                    FASTAPI BACKEND                               │
│                  (http://localhost:8000)                         │
│                                                                   │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                    main.py                              │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐           │    │
│  │  │  /upload │  │  /query  │  │ /health  │           │    │
│  │  └──────────┘  └──────────┘  └──────────┘           │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                   │
│  ┌─────────────────── SERVICES ────────────────────────┐       │
│  │                                                       │       │
│  │  ┌──────────────┐  ┌──────────────┐                │       │
│  │  │ PDF Parser   │  │  Embeddings  │                │       │
│  │  │  (PyMuPDF)   │  │   (Gemini)   │                │       │
│  │  └──────────────┘  └──────────────┘                │       │
│  │                                                       │       │
│  │  ┌──────────────┐  ┌──────────────┐                │       │
│  │  │ Vector Store │  │  LLM Service │                │       │
│  │  │  (Pinecone)  │  │    (Groq)    │                │       │
│  │  └──────────────┘  └──────────────┘                │       │
│  └───────────────────────────────────────────────────────┘       │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            │ External API Calls
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────▼────────┐  ┌──────▼──────┐  ┌────────▼────────┐
│   PINECONE     │  │   GEMINI    │  │      GROQ       │
│  Vector DB     │  │  Embeddings │  │   LLM API       │
│                │  │     API     │  │  (Llama 3.1)    │
└────────────────┘  └─────────────┘  └─────────────────┘
```

## RAG Pipeline Flow

```
┌──────────────────────────────────────────────────────────────┐
│                    1. INGESTION PHASE                        │
└──────────────────────────────────────────────────────────────┘

    PDF Upload
        │
        ▼
    ┌────────────────┐
    │  PDF Parser    │ ──► Extract Text (chunks)
    │   (PyMuPDF)    │ ──► Extract Images
    │                │ ──► Extract Metadata
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Chunking     │ ──► 500 chars per chunk
    │                │ ──► 50 chars overlap
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Gemini       │ ──► Generate embeddings
    │   Embeddings   │ ──► 768 dimensions
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Pinecone     │ ──► Store vectors
    │   Vector DB    │ ──► Store metadata
    └────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                    2. RETRIEVAL PHASE                        │
└──────────────────────────────────────────────────────────────┘

    User Query
        │
        ▼
    ┌────────────────┐
    │   Gemini       │ ──► Generate query embedding
    │   Embeddings   │ ──► Same model as documents
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Pinecone     │ ──► Similarity search
    │   Search       │ ──► Cosine distance
    │                │ ──► Top-k results (5)
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Results      │ ──► Text chunks
    │   Formatter    │ ──► Images (base64)
    │                │ ──► Metadata
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Context      │ ──► Combine chunks
    │   Assembly     │ ──► Prepare prompt
    └───────┬────────┘
            │
            ▼
    ┌────────────────┐
    │   Groq LLM     │ ──► Generate summary
    │  (Llama 3.1)   │ ──► Temp: 0.3
    │                │ ──► Max tokens: 1000
    └───────┬────────┘
            │
            ▼
    Final Response
    (Summary + Images + Sources)
```

## Data Flow

```
┌─────────────┐
│   PDF File  │
└──────┬──────┘
       │
       ▼
┌────────────────────────────────────┐
│         Text Content               │
│  "This document discusses..."      │
└───────┬────────────────────────────┘
        │
        ▼ (Embedding)
┌────────────────────────────────────┐
│      Vector (768 dimensions)       │
│  [0.123, -0.456, 0.789, ...]      │
└───────┬────────────────────────────┘
        │
        ▼ (Store in Pinecone)
┌────────────────────────────────────┐
│      Vector Database               │
│  ID: "text_file_0"                │
│  Vector: [0.123, ...]             │
│  Metadata: {content, page, ...}   │
└───────┬────────────────────────────┘
        │
        ▼ (Query time)
┌────────────────────────────────────┐
│      User Query                    │
│  "What is this about?"            │
└───────┬────────────────────────────┘
        │
        ▼ (Embedding)
┌────────────────────────────────────┐
│      Query Vector                  │
│  [0.234, -0.567, 0.890, ...]      │
└───────┬────────────────────────────┘
        │
        ▼ (Similarity Search)
┌────────────────────────────────────┐
│      Relevant Chunks               │
│  1. "This document discusses..."   │
│  2. "The main finding is..."       │
│  3. [Image of chart]              │
└───────┬────────────────────────────┘
        │
        ▼ (LLM Generation)
┌────────────────────────────────────┐
│      AI Summary                    │
│  "Based on the document, the key   │
│   points are: 1) ..., 2) ..."     │
└────────────────────────────────────┘
```

## Component Interaction

```
Frontend Components:
┌──────────────────────────────────────────────────┐
│  page.tsx (Main Page)                            │
│    │                                              │
│    ├──► UploadSection.tsx                        │
│    │      │                                       │
│    │      └──► POST /upload ──► Backend          │
│    │                                              │
│    ├──► QuerySection.tsx                         │
│    │      │                                       │
│    │      └──► POST /query ──► Backend           │
│    │                                              │
│    └──► ResultsSection.tsx                       │
│           │                                       │
│           └──► Display: Summary + Images         │
└──────────────────────────────────────────────────┘

Backend Services:
┌──────────────────────────────────────────────────┐
│  main.py (FastAPI App)                           │
│    │                                              │
│    ├──► pdf_parser.py                            │
│    │      ├──► Extract text                      │
│    │      └──► Extract images                    │
│    │                                              │
│    ├──► embeddings.py                            │
│    │      ├──► embed_text()                      │
│    │      └──► embed_query()                     │
│    │                                              │
│    ├──► vector_store.py                          │
│    │      ├──► add_documents()                   │
│    │      └──► search()                          │
│    │                                              │
│    └──► llm_service.py                           │
│           └──► generate_summary()                │
└──────────────────────────────────────────────────┘
```

## Deployment Architecture (Example)

```
Production Setup:

┌─────────────────────────────────────────────────┐
│             CDN / Edge Network                   │
│              (Vercel Edge)                       │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│          Next.js Frontend                        │
│          (Vercel Deployment)                     │
└─────────────────┬───────────────────────────────┘
                  │ HTTPS
                  ▼
┌─────────────────────────────────────────────────┐
│          FastAPI Backend                         │
│          (AWS EC2 / Docker)                      │
│          ┌────────────────┐                      │
│          │   Nginx Proxy  │                      │
│          └────────┬───────┘                      │
│                   │                              │
│          ┌────────▼───────┐                      │
│          │  uvicorn       │                      │
│          │  workers: 4    │                      │
│          └────────────────┘                      │
└─────────────────┬───────────────────────────────┘
                  │
         ┌────────┼────────┐
         │        │        │
    ┌────▼───┐ ┌─▼──────┐ ┌─▼─────┐
    │Pinecone│ │ Gemini │ │ Groq  │
    └────────┘ └────────┘ └───────┘
```
