# Commands Reference

## Initial Setup

### Backend Setup (Windows)

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

### Backend Setup (Mac/Linux)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

### Frontend Setup

```bash
cd frontend
npm install
```

## Running the Application

### Start Backend

```bash
cd backend
# Activate venv first (see above)
python main.py
```

Or with uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Start Frontend

```bash
cd frontend
npm run dev
```

## Development Commands

### Backend

**Run with auto-reload**:

```bash
uvicorn main:app --reload
```

**Check Python version**:

```bash
python --version
```

**Install new package**:

```bash
pip install package-name
pip freeze > requirements.txt
```

**Check logs**:

```bash
# Logs appear in terminal
```

### Frontend

**Development mode**:

```bash
npm run dev
```

**Build for production**:

```bash
npm run build
```

**Start production server**:

```bash
npm start
```

**Lint code**:

```bash
npm run lint
```

## Testing Commands

### Test Backend

**Health check**:

```bash
curl http://localhost:8000/health
```

**Upload PDF** (PowerShell):

```powershell
$file = Get-Item "path\to\your.pdf"
$boundary = [System.Guid]::NewGuid().ToString()
$headers = @{"Content-Type" = "multipart/form-data; boundary=$boundary"}
Invoke-WebRequest -Uri "http://localhost:8000/upload" -Method Post -InFile $file -Headers $headers
```

**Upload PDF** (curl):

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@/path/to/your.pdf"
```

**Query**:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is this document about?"}'
```

**Reset database**:

```bash
curl -X DELETE http://localhost:8000/reset
```

### Test Frontend

Visit: http://localhost:3000

## Database Commands

### Pinecone

**List indexes** (Python):

```python
from pinecone import Pinecone
pc = Pinecone(api_key="your_key")
print(pc.list_indexes())
```

**Check index stats** (Python):

```python
from pinecone import Pinecone
pc = Pinecone(api_key="your_key")
index = pc.Index("pdf-rag-index")
print(index.describe_index_stats())
```

## Troubleshooting Commands

### Backend Issues

**Check if port 8000 is in use**:

```bash
# Windows
netstat -ano | findstr :8000

# Mac/Linux
lsof -i :8000
```

**Kill process on port 8000**:

```bash
# Windows
# Find PID from netstat, then:
taskkill /PID <PID> /F

# Mac/Linux
kill -9 $(lsof -t -i:8000)
```

**Reinstall dependencies**:

```bash
cd backend
rm -rf venv
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Frontend Issues

**Clear Next.js cache**:

```bash
cd frontend
rm -rf .next
npm run dev
```

**Reinstall dependencies**:

```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Check Node version**:

```bash
node --version
npm --version
```

## Environment Management

### Check environment variables

**Backend**:

```bash
cd backend
cat .env  # Mac/Linux
type .env  # Windows
```

**Frontend**:

```bash
cd frontend
cat .env.local  # Mac/Linux
type .env.local  # Windows
```

### Validate API keys

**Test Pinecone**:

```python
from pinecone import Pinecone
pc = Pinecone(api_key="your_key")
print(pc.list_indexes())
```

**Test Gemini**:

```python
import google.generativeai as genai
genai.configure(api_key="your_key")
print(genai.list_models())
```

**Test Groq**:

```python
from groq import Groq
client = Groq(api_key="your_key")
print(client.models.list())
```

## Git Commands

**Initialize repo**:

```bash
git init
git add .
git commit -m "Initial commit: Agentic RAG pipeline"
```

**Create .gitignore** (already done):

```bash
# File already exists in project root
```

**Commit changes**:

```bash
git add .
git commit -m "Your commit message"
```

## Production Deployment

### Backend (Example with Docker)

**Create Dockerfile**:

```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Build and run**:

```bash
docker build -t agentic-rag-backend .
docker run -p 8000:8000 --env-file .env agentic-rag-backend
```

### Frontend (Example with Vercel)

```bash
cd frontend
npm run build
# Deploy to Vercel
vercel --prod
```

## Useful Shortcuts

**Full reset**:

```bash
# Backend
cd backend
rm -rf venv __pycache__ uploads
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf .next node_modules
npm install
```

**Quick test**:

```bash
# Terminal 1
cd backend && python main.py

# Terminal 2
cd frontend && npm run dev

# Terminal 3
curl http://localhost:8000/health
```

## Monitoring

**Watch backend logs**:

```bash
cd backend
python main.py | tee logs.txt
```

**Watch frontend logs**:

```bash
cd frontend
npm run dev | tee logs.txt
```

## Performance Testing

**Load test with Apache Bench**:

```bash
ab -n 100 -c 10 http://localhost:8000/health
```

**Memory usage (Python)**:

```bash
pip install memory-profiler
python -m memory_profiler main.py
```
