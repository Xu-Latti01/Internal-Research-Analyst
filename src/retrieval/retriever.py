from typing import List
from ..embeddings.vector_store import VectorStore
from ..config.settings import MAX_RESULTS
from ..config.logger import get_logger

logger = get_logger(__name__)

class Retriever:
    def __init__(self, store: VectorStore, k: int = MAX_RESULTS, namespace: str = "default"):
        self.store = store
        self.k = k
        self.namespace = namespace
    
    def retrieve(self, query: str):
        logger.info(f"Retrieving top {self.k} documents for query: {query}")
        docs = self.store.similarity_search(query, k=self.k, namespace=self.namespace)
        logger.info(f"Retrieved {len(docs)} documents")
        return docs