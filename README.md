# 🚀 Agentic RAG Pipeline
![Alt Text](image.png)

A sophisticated RAG (Retrieval-Augmented Generation) system that processes PDFs, extracts text and images, and provides intelligent query responses using semantic search and AI-powered summaries.

## 📋 Features

- **PDF Processing**: Extract text, images, tables, and charts from PDF documents
- **Semantic Search**: Powered by Google Gemini embeddings
- **Vector Database**: Pinecone for efficient similarity search
- **AI Summaries**: Groq LLM with Llama 3.1 for generating contextual responses
- **Modern UI**: Clean Next.js interface with dark mode support
- **FastAPI Backend**: High-performance REST API

## 🏗️ Architecture

```
Frontend (Next.js) → Backend (FastAPI) → {
  - PDF Parser (PyMuPDF)
  - Embedding Service (Gemini)
  - Vector Store (Pinecone)
  - LLM Service (Groq)
}
```

## 📦 Tech Stack

### Backend

- FastAPI
- PyMuPDF (PDF parsing)
- Google Gemini (Embeddings)
- Pinecone (Vector Database)
- Groq (LLM)

### Frontend

- Next.js 15
- React 19
- TypeScript
- Tailwind CSS

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Pinecone account
- Google API key (for Gemini)
- Groq API key

### Backend Setup

1. Navigate to the backend directory:

```bash
cd backend
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create `.env` file:

```bash
cp .env.example .env
```

5. Fill in your API keys in `.env`:

```
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=pdf-rag-index
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

6. Run the backend:

```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Run the development server:

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 🔑 API Keys Setup

### Pinecone

1. Sign up at [Pinecone](https://www.pinecone.io/)
2. Create a new index or use existing one
3. Copy your API key and environment

### Google Gemini

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create an API key
3. Copy the key

### Groq

1. Sign up at [Groq](https://console.groq.com/)
2. Generate an API key
3. Copy the key

## 📡 API Endpoints

### Upload PDF

```
POST /upload
Content-Type: multipart/form-data
Body: file (PDF)
```

### Query Documents

```
POST /query
Content-Type: application/json
Body: { "query": "your question" }
```

### Health Check

```
GET /health
```

### Reset Database

```
DELETE /reset
```

## 💡 Usage

1. **Upload a PDF**: Click the upload section and select a PDF file
2. **Wait for Processing**: The system will extract text and images
3. **Ask Questions**: Type your query in the query section
4. **View Results**: Get AI-generated summaries with relevant images and sources

## 🎯 Key Concepts

### RAG (Retrieval-Augmented Generation)

1. **Indexing**: PDFs are parsed and embedded into vectors
2. **Retrieval**: User queries are matched against the vector database
3. **Generation**: LLM generates contextual responses using retrieved information

### Semantic Search

- Uses Gemini embeddings (768 dimensions)
- Cosine similarity for matching
- Top-k retrieval for relevant results

### Multi-Modal Retrieval

- Supports text chunks
- Extracts and indexes images
- Maintains context with metadata

## 🔧 Configuration

### Backend Configuration

- `CHUNK_SIZE`: Text chunk size (default: 500 characters)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 50 characters)
- `TOP_K`: Number of results to retrieve (default: 5)

### LLM Configuration

- Model: `llama-3.1-8b-instant`
- Temperature: `0.3`
- Max Tokens: `1000`

## 📝 Notes

- Maximum PDF upload size: 50MB
- Supported format: PDF only
- Images are automatically resized to 800x800px
- Embeddings use Gemini's `embedding-001` model

## 🐛 Troubleshooting

### Backend won't start

- Check if all API keys are set correctly in `.env`
- Ensure Python dependencies are installed
- Verify Pinecone index is created

### Frontend can't connect

- Ensure backend is running on port 8000
- Check CORS settings if deployed
- Verify API endpoints in frontend code

### Upload fails

- Check PDF file size (max 50MB)
- Ensure file is a valid PDF
- Check backend logs for errors

## 📄 License

MIT

## 🤝 Contributing

Feel free to submit issues and pull requests!
