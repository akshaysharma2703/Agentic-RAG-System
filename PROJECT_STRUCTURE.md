# Project Structure

```
agentic-pdf/
├── backend/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── pdf_parser.py          # PDF text & image extraction
│   │   ├── embeddings.py           # Gemini embeddings service
│   │   ├── vector_store.py         # Pinecone vector database
│   │   └── llm_service.py          # Groq LLM for summaries
│   ├── main.py                     # FastAPI application
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example                # Environment variables template
│   └── README.md
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx                # Main page component
│   │   ├── layout.tsx              # Root layout
│   │   └── globals.css             # Global styles
│   ├── components/
│   │   ├── UploadSection.tsx       # PDF upload UI
│   │   ├── QuerySection.tsx        # Query input UI
│   │   └── ResultsSection.tsx      # Results display UI
│   ├── package.json
│   ├── .env.example
│   └── README.md
│
├── README.md                        # Main documentation
├── QUICKSTART.md                    # Quick start guide
├── TEST_PDFS.md                     # Testing guidelines
├── setup.bat                        # Windows setup script
├── setup.sh                         # Unix setup script
└── .gitignore

```

## Technology Stack

### Backend

- **Framework**: FastAPI
- **PDF Processing**: PyMuPDF (fitz)
- **Embeddings**: Google Gemini (`embedding-001`)
- **Vector DB**: Pinecone
- **LLM**: Groq (llama-3.1-8b-instant)
- **Image Processing**: Pillow

### Frontend

- **Framework**: Next.js 15
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State**: React Hooks

## API Endpoints

### Backend (http://localhost:8000)

| Method | Endpoint | Description              |
| ------ | -------- | ------------------------ |
| GET    | /        | Root endpoint            |
| POST   | /upload  | Upload and process PDF   |
| POST   | /query   | Query the knowledge base |
| GET    | /health  | Health check             |
| DELETE | /reset   | Reset vector database    |

## Key Features

### 1. PDF Processing

- Extracts text with chunking (500 chars, 50 overlap)
- Extracts images, tables, and charts
- Converts images to base64
- Generates image descriptions

### 2. Semantic Search

- Uses Gemini embeddings (768 dimensions)
- Stores in Pinecone vector database
- Cosine similarity matching
- Top-k retrieval (default: 5)

### 3. AI Summaries

- Groq LLM with Llama 3.1
- Temperature: 0.3 (focused responses)
- Max tokens: 1000
- Context-aware generation

### 4. Multi-Modal Retrieval

- Returns text chunks
- Returns relevant images
- Maintains metadata
- Source attribution

## Configuration

### Backend Environment Variables

```env
PINECONE_API_KEY=your_key
PINECONE_ENVIRONMENT=your_env
PINECONE_INDEX_NAME=pdf-rag-index
GOOGLE_API_KEY=your_key
GROQ_API_KEY=your_key
```

### Frontend Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Development Workflow

1. **Start Backend**:

   ```bash
   cd backend
   python main.py
   ```

2. **Start Frontend**:

   ```bash
   cd frontend
   npm run dev
   ```

3. **Upload PDF**: Use the upload section
4. **Query**: Enter questions in the query section
5. **View Results**: See AI summaries with images

## RAG Pipeline Flow

```
1. PDF Upload
   ↓
2. Text & Image Extraction (PyMuPDF)
   ↓
3. Chunking & Processing
   ↓
4. Embedding Generation (Gemini)
   ↓
5. Vector Storage (Pinecone)
   ↓
6. User Query
   ↓
7. Query Embedding (Gemini)
   ↓
8. Similarity Search (Pinecone)
   ↓
9. Context Assembly
   ↓
10. LLM Summary (Groq)
    ↓
11. Response with Images
```

## Important Notes

- PDF max size: 50MB
- Images resized to 800x800px
- Text chunks: 500 characters
- Overlap: 50 characters
- Top-k results: 5
- LLM temperature: 0.3
- Max tokens: 1000

## Testing Checklist

- [ ] Backend starts without errors
- [ ] Frontend loads at localhost:3000
- [ ] Health check returns "healthy"
- [ ] PDF upload works
- [ ] Processing extracts text
- [ ] Processing extracts images
- [ ] Query returns results
- [ ] AI summary is generated
- [ ] Images are displayed
- [ ] Sources are shown

## Deployment Considerations

- Set up proper CORS for production
- Use environment-specific configs
- Implement rate limiting
- Add authentication if needed
- Monitor API usage (Pinecone, Gemini, Groq)
- Consider caching for frequent queries
- Implement proper error logging
