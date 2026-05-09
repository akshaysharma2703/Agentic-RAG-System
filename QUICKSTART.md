# 🚀 Quick Start Guide

## Prerequisites Check

Before starting, make sure you have:

- [ ] Python 3.10 or higher installed
- [ ] Node.js 18 or higher installed
- [ ] Pinecone account created
- [ ] Google API key for Gemini
- [ ] Groq API key

## Step-by-Step Setup

### 1. Get API Keys

#### Pinecone

1. Visit https://www.pinecone.io/
2. Sign up for a free account
3. Create a new project
4. Copy your API key and environment name

#### Google Gemini

1. Visit https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the generated key

#### Groq

1. Visit https://console.groq.com/
2. Sign up and verify your email
3. Go to API Keys section
4. Generate a new key and copy it

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

Now edit the `.env` file and add your keys:

```env
PINECONE_API_KEY=your_pinecone_key_here
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=pdf-rag-index
GOOGLE_API_KEY=your_google_key_here
GROQ_API_KEY=your_groq_key_here
```

### 3. Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

### 4. Start the Application

#### Terminal 1 - Backend:

```bash
cd backend
python main.py
```

Wait for the message: "Application startup complete" at http://localhost:8000

#### Terminal 2 - Frontend:

```bash
cd frontend
npm run dev
```

Wait for the message: "Ready on http://localhost:3000"

### 5. Use the Application

1. Open your browser and go to http://localhost:3000
2. Upload a PDF file using the upload section
3. Wait for processing to complete
4. Enter a query in the query section
5. View AI-generated summaries with images!

## Testing the Setup

### Test Backend

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "services": {
    "pdf_parser": "active",
    "embedding_service": "active",
    "vector_store": "active",
    "llm_service": "active"
  }
}
```

### Test Frontend

Visit http://localhost:3000 - you should see the "Agentic RAG Pipeline" interface

## Common Issues

### Backend Issues

**Issue**: `ModuleNotFoundError`
**Solution**: Make sure virtual environment is activated and dependencies are installed

**Issue**: `ValueError: GOOGLE_API_KEY not found`
**Solution**: Check that your `.env` file exists and contains all required keys

**Issue**: `Pinecone connection error`
**Solution**: Verify your Pinecone API key and environment are correct

### Frontend Issues

**Issue**: `Cannot connect to backend`
**Solution**: Make sure backend is running on port 8000

**Issue**: `Module not found`
**Solution**: Run `npm install` in the frontend directory

## Next Steps

1. Try uploading a sample PDF
2. Test different types of queries
3. Explore the retrieved images and sources
4. Adjust the LLM temperature in `backend/services/llm_service.py` for different response styles

## Support

For issues or questions:

1. Check the logs in both terminals
2. Review the README.md for detailed information
3. Ensure all API keys are valid and have sufficient quota

## Demo Tips

For your live demo:

1. Prepare sample PDFs with images and charts
2. Test queries beforehand
3. Show the vector database search results
4. Demonstrate the multi-modal retrieval (text + images)
5. Explain the RAG pipeline flow
6. Show how embeddings work for semantic search

Happy coding! 🚀
