# Agentic RAG Pipeline Backend

This is the backend service for the Agentic RAG pipeline that processes PDFs and provides intelligent querying capabilities.

## Features

- PDF parsing with text, image, table, and chart extraction
- Gemini embeddings for semantic search
- Pinecone vector database for efficient retrieval
- Groq LLM for generating summaries
- FastAPI for high-performance API endpoints

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

3. Fill in your API keys in `.env`:
   - `PINECONE_API_KEY`: Your Pinecone API key
   - `PINECONE_ENVIRONMENT`: Your Pinecone environment
   - `GOOGLE_API_KEY`: Your Google API key for Gemini
   - `GROQ_API_KEY`: Your Groq API key

4. Run the server:

```bash
python main.py
```

Or with uvicorn:

```bash
uvicorn main:app --reload
```

## API Endpoints

- `POST /upload` - Upload and process a PDF file
- `POST /query` - Query the knowledge base
- `GET /health` - Health check
- `DELETE /reset` - Reset the vector database

## Architecture

- **PDF Parser**: Extracts text, images, and other visual elements from PDFs
- **Embedding Service**: Uses Google Gemini to generate embeddings
- **Vector Store**: Manages Pinecone vector database operations
- **LLM Service**: Uses Groq with Llama 3.1 for text generation
