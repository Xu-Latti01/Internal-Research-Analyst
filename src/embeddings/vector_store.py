from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from src.config.settings import VECTORSTORE_PATH, EMBED_MODEL, OPENAI_API_KEY
from src.config.logger import get_logger
import os

logger = get_logger(__name__)

class VectorStore:
    def __init__(self, path: str = VECTORSTORE_PATH):
        self.path = path
        self._db = None

    def _get_client(self):
        if self._db is None:
            if not OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY is not set but is required for embeddings.")

            embedding = OpenAIEmbeddings(
                model=EMBED_MODEL,
                openai_api_key=OPENAI_API_KEY
            )

            self._db = Chroma(
                persist_directory=self.path,
                embedding_function=embedding
            )

        return self._db
    
    def similarity_search(self, query: str, k: int = 5, namespace: str = "default"):
        client = self._get_client()
        return client.similarity_search(query, k=k)

    def add_documents(self, docs):
        client = self._get_client()
        logger.info(f"Adding {len(docs)} documents to VectorStore at {self.path}")

        client.add_documents(docs)

        logger.info("Documents successfully stored in Chroma")