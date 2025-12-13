from typing import List
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from ..config.settings import OPENAI_API_KEY, EMBED_MODEL
from ..config.logger import get_logger
import os

logger = get_logger(__name__)

class Embedder:
    def __init__(self, model: str = None):
        self.model = model or EMBED_MODEL
        if not OPENAI_API_KEY:
            logger.warning("No OPENAI_API_KEY provided. Embeddings may not work properly.")
        
        self._client = OpenAIEmbeddings(
            model = self.model,
            openai_api_key = OPENAI_API_KEY
        )

    def embed_documents(self, documents: List[Document]):
        logger.info("Embedding documents via OpenAIEmbeddings wrapper")
        texts = [d.page_content for d in documents]
        return self._client.embed_documents(texts)