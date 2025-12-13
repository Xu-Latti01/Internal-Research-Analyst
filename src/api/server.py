from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from fastapi.responses import HTMLResponse
import shutil
from fastapi.responses import HTMLResponse
from pathlib import Path
from ..embeddings.vector_store import VectorStore
from ..embeddings.embedder import Embedder
from ..ingestion.pipeline import run_ingestion_pipeline
from ..agent.analyst_agent import AnalystAgent
from ..config.logger import get_logger

logger = get_logger(__name__)
app = FastAPI(title = "Research Analyst API")

DATA_DIR = Path.cwd() / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

vector_store = VectorStore()
embedder = Embedder()
ingester = run_ingestion_pipeline()
agent = AnalystAgent(vector_store)

@app.post("/ingest/")
async def ingest_files(file: list[UploadFile] = File(...), namespace: str = "default"):
    try:
        dest = DATA_DIR / file.filename
        with dest.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        ingester.ingest([str(dest)], namespace=namespace)
        return JSONResponse({"status": "ok", "filename": file.filename})
    except Exception as e:
        logger.exception(f"Ingestion failed")
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/query/")
def query(q: str):
    try:
        resp = agent.answer_query(q)
        return JSONResponse({"answer": resp})
    except Exception as e:
        logger.exception("Query failed")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>Internal Research Analyst</title>
        <style>
            body {
                font-family: Arial;
                padding: 40px;
                max-width: 700px;
                margin: auto;
                background: #fafafa;
            }
            h2 { color: #333; }
            .box {
                background: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 6px rgba(0,0,0,0.1);
            }
            input {
                width: 100%;
                padding: 12px;
                font-size: 16px;
                margin-top: 10px;
                border-radius: 6px;
                border: 1px solid #ccc;
            }
            button {
                margin-top: 15px;
                padding: 10px 20px;
                font-size: 16px;
                border: none;
                color: white;
                background: #4a79ff;
                border-radius: 6px;
                cursor: pointer;
            }
            button:hover {
                background: #3b63d6;
            }
        </style>
    </head>

    <body>
        <h2>Internal Research Analyst</h2>
        <div class="box">
            <form action="/ask" method="get">
                <label>Ask a Question:</label>
                <input type="text" name="q" required>
                <button type="submit">Submit</button>
            </form>
        </div>
    </body>
    </html>
    """

@app.get("/ask")
def ask(q: str):
    answer = agent.answer_query(q)

    html = f"""
    <html>
    <body style="font-family: Arial; padding: 40px; max-width: 700px; margin:auto;">
        <h2>Question</h2>
        <p>{q}</p>

        <h2>Answer</h2>
        <p>{answer}</p>

        <br><br>
        <a href="/" style="color: #4a79ff;"> Ask another question</a>
    </body>
    </html>
    """
    return HTMLResponse(html)