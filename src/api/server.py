from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import shutil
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
