from typing import List, Optional
from langchain_chroma import Chroma
from langchain_core.documents import Document
from .embedder import Embedder
from langchain_openai import OpenAIEmbeddings
from ..config.settings import VECTORSTORE_PATH, EMBED_MODEL, API_KEY
from ..config.logger import get_logger
import os

logger = get_logger(__name__)

class VectorStore:
    def __init__(self, path=VECTORSTORE_PATH):
        self.path = path
        self._client = None
        self.db = None

    def _get_client(self):
        if self._client is None:
            if not API_KEY:
                logger.warning("No OpenAI API key provided. VectorStore may not work properly.")
            
            embedder = OpenAIEmbeddings(model=EMBED_MODEL, openai_api_key=API_KEY)
            self._client = Chroma(persist_directory=self.path,embedding_function=embedder.embed_query)
        return self._client

    def add_documents(self, docs: List[Document], embedder, namespace: str = "default"):
        client = self._get_client()
        logger.info(f"Adding {len(docs)} documents to VectorStore at {self.path}")

        embedder = embedder or OpenAIEmbeddings(model=EMBED_MODEL, openai_api_key=API_KEY)
        embeddings = embedder.embed_documents(docs)

        client.add_documents(docs, embeddings=embeddings)
        client.persist()
        logger.info(f"Added {len(docs)} documents successfully")

    def similarity_search(self, query: str, k: int = 5, namespace: str = "default"):
        client = self._get_client()
        results = client.similarity_search(query, k=k, namespace=namespace)
        return results
    
    def delete_collection(self):
        client = self._get_client()
        client.delete_collection()