from typing import List
from langchain_core.documents import Document
from pypdf import PdfReader
import os
from ..config.logger import get_logger

logger = get_logger(__name__)

DATA_RAW_PATH = "data/raw/"

def load_raw_documents() -> List[Document]:
    docs = []
    for filename in os.listdir(DATA_RAW_PATH):
        if filename.lower().endswith(".pdf"):
            path = os.path.join(DATA_RAW_PATH, filename)
            reader = PdfReader(path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""

            docs.append(Document(
                page_content=text,
                metadata={"source": filename}
            ))
            logger.info(f"Loaded PDF: {filename}")

    logger.info(f"Total raw documents loaded: {len(docs)}")
    return docs