from .loaders import load_raw_documents
from .chunker import chunk_documents
from ..embeddings.embedder import Embedder
from ..embeddings.vector_store import VectorStore
from ..config.logger import get_logger

logger = get_logger(__name__)

def run_ingestion_pipeline():
    logger.info("Starting ingestion pipeline...")

    docs = load_raw_documents()
    logger.info(f"Loaded {len(docs)} raw documents")

    if len(docs) == 0:
        logger.warning("No documents found in data/raw/. Ingestion stopped.")
        return

    chunks = chunk_documents(docs)
    logger.info(f"Created {len(chunks)} document chunks")

    embedder = Embedder()
    vs = VectorStore()
    vs.add_documents(chunks, embedder)

    logger.info("Ingestion pipeline completed successfully.")