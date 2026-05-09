from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import logging
from typing import List, Dict, Any
import base64

from services.pdf_parser import PDFParser
from services.embeddings import EmbeddingService
from services.vector_store import VectorStore
from services.llm_service import LLMService

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Agentic RAG Pipeline API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Initialize services
pdf_parser = PDFParser()
embedding_service = EmbeddingService()
vector_store = VectorStore(embedding_service)
llm_service = LLMService()

# Create uploads directory
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    summary: str
    sources: List[Dict[str, Any]]
    images: List[str]


@app.get("/")
async def root():
    return {"message": "Agentic RAG Pipeline API is running"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload and process a PDF file
    """
    try:
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Save uploaded file
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        logger.info(f"Processing PDF: {file.filename}")
        
        # Parse PDF
        parsed_data = pdf_parser.parse_pdf(file_path)
        logger.info(f"Extracted {len(parsed_data['chunks'])} chunks and {len(parsed_data['images'])} images")
        
        # Store in vector database
        vector_store.add_documents(
            chunks=parsed_data['chunks'],
            images=parsed_data['images'],
            metadata={'filename': file.filename}
        )
        
        return {
            "message": "PDF processed successfully",
            "filename": file.filename,
            "chunks": str(len(parsed_data['chunks'])),
            "images": str(len(parsed_data['images']))
        }
    
    except Exception as e:
        logger.error(f"Error processing PDF: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """
    Query the vector database and get AI-generated summary
    """
    try:
        logger.info(f"Processing query: {request.query}")
        
        # Search vector database
        search_results = vector_store.search(request.query, top_k=5)
        
        if not search_results:
            return QueryResponse(
                summary="No relevant information found in the database.",
                sources=[],
                images=[]
            )
        
        # Extract text chunks and images
        text_chunks = []
        images = []
        sources = []
        
        for result in search_results:
            if result['type'] == 'text':
                text_chunks.append(result['content'])
                sources.append({
                    'type': 'text',
                    'content': result['content'][:200] + '...',
                    'score': result['score']
                })
            elif result['type'] == 'image':
                images.append(result['image_base64'])
                sources.append({
                    'type': 'image',
                    'description': result.get('description', 'Image'),
                    'score': result['score']
                })
        
        # Generate summary using LLM
        context = "\n\n".join(text_chunks)
        summary = llm_service.generate_summary(
            query=request.query,
            context=context,
            num_images=len(images)
        )
        
        logger.info(f"Generated summary for query: {request.query}")
        
        return QueryResponse(
            summary=summary,
            sources=sources,
            images=images
        )
    
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "services": {
            "pdf_parser": "active",
            "embedding_service": "active",
            "vector_store": "active",
            "llm_service": "active"
        }
    }


@app.delete("/reset")
async def reset_database():
    """
    Reset the vector database
    """
    try:
        vector_store.reset()
        return {"message": "Database reset successfully"}
    except Exception as e:
        logger.error(f"Error resetting database: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error resetting database: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
