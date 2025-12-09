from typing import List
from ..config.logger import get_logger
from langchain_core.documents import Document

logger = get_logger(__name__)

def build_context_from_docs(docs: List[Document], max_chars: int = 4000) -> str:
    context_parts = []
    total = 0
    for d in docs:
        piece = d.page_content.strip()
        if not piece:
            continue
        src = d.metadata.get("source", "unknown")
        snippet = f"[Source: {src}]\n{piece}\n\n"
        if total + len(snippet) > max_chars:
            break
        context_parts.append(snippet)
        total += len(snippet)
    ctx = "\n".join(context_parts)
    logger.debug(f"Built context of length {len(ctx)}")
    return ctx