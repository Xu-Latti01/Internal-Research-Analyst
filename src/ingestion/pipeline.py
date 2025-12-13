from .loaders import load_raw_documents
from .chunker import chunk_documents
from ..embeddings.vector_store import VectorStore
from ..config.logger import get_logger

logger = get_logger(__name__)

def run_ingestion_pipeline():
    logger.info("Starting ingestion pipeline...")

    docs = load_raw_documents()
    if not docs:
        logger.warning("No raw documents found.")
        return

    logger.info(f"Loaded {len(docs)} raw documents")

    chunks = chunk_documents(docs)
    logger.info(f"Created {len(chunks)} document chunks")

    vs = VectorStore()
    vs.add_documents(chunks)

    logger.info