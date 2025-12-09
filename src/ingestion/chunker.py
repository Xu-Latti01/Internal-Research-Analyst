from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from typing import List
from ..config.settings import CHUNK_SIZE, CHUNK_OVERLAP
from ..config.logger import get_logger

logger = get_logger(__name__)

def chunk_documents(docs: List[Document], chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP) -> List[Document]:
    logger.info(f"Chunking {len(docs)} documents (size = {chunk_size}), overlap = {chunk_overlap}")
    splitter = RecursiveCharacterTextSplitter(chunk_size = chunk_size, chunk_overlap = chunk_overlap)
    chunks = splitter.split_documents(docs)
    logger.info(f"Created {len(chunks)} chunks")
    return chunks