from typing import Literal
from ..config.logger import get_logger

logger = get_logger(__name__)

def route_query(query: str) -> Literal["short", "long", "compare", "summarise", "default"]:
    q = query.lower()
    if any(w in q for w in ["compare", "versus", "vs", "difference"]):
        intent = "compare"
    elif any(w in q for w in ["summarise", "summary", "summarize", "overview", "tl;dr"]):
        intent = "summarise"
    elif len(q.split()) < 6:
        intent = "short"
    elif len(q.split()) > 50:
        intent = "long"
    else:
        intent = "default"
    logger.info(f"Routed query to intent: {intent}")
    return intent