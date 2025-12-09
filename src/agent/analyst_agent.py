from typing import List, Optional
from ..embeddings.vector_store import VectorStore
from ..retrieval.retriever import Retriever
from ..retrieval.query_router import route_query
from ..llm.models import LLM
from ..llm.prompts import SUMMARISE_PROMPT, COMPARE_PROMPT, SHORT_ANSWER_PROMPT
from ..agent.reasoning import build_context_from_docs
from ..config.logger import get_logger
from langchain_core.documents import Document

logger = get_logger(__name__)

class AnalystAgent:
    def __init__(self, store: VectorStore, llm: Optional[LLM] = None, k: int = None):
        self.store = store
        self.retriever = Retriever(store, k=k or 5)
        self.llm = llm or LLM()

    def answer_query(self, query: str, namespace: str = "default") -> str:
        intent = route_query(query)
        docs = self.retriever.retrieve(query)
        if not docs:
            return "No relavent documents found"
    
        if intent == "summarise":
            context = build_context_from_docs(docs)
            messages = SUMMARISE_PROMPT(context, query)
            return self.llm.chat(messages)
        
        if intent == "compare":
            mid = max(1, len(docs) // 2)
            a_docs = docs[:mid]
            b_docs = docs[mid:]
            a_context = build_context_from_docs(a_docs)
            b_context = build_context_from_docs(b_docs)
            messages = COMPARE_PROMPT(a_context, b_context, query)
            return self.llm.chat(messages)
        
        if intent == "short":
            context = build_context_from_docs(docs, max_chars=2000)
            messages = SHORT_ANSWER_PROMPT(context, query)
            return self.llm.chat(messages)
        
        context = build_context_from_docs(docs)
        messages = SUMMARISE_PROMPT(context, query)
        return self.llm.chat(messages)
    
    def summarise_documents(self, doc_source: str, namespace: str = "default") -> str:
        docs = self.store.similarity_search(doc_source, k=5, namespace=namespace)
        context = build_context_from_docs(docs)
        messages = SUMMARISE_PROMPT(context, f"Summarise the documents from source: {doc_source}")
        return self.llm.chat(messages)
        
    def compare_documents(self, source_a: str, source_b: str, namespace: str = "default") -> str:
        docs_a = self.store.similarity_search(source_a, k=5, namespace=namespace)
        docs_b = self.store.similarity_search(source_b, k=5, namespace=namespace)
        a_context = build_context_from_docs(docs_a)
        b_context = build_context_from_docs(docs_b)
        messages = COMPARE_PROMPT(a_context, b_context, f"Compare the documents from source: {source_a} and {source_b}")
        return self.llm.chat(messages)