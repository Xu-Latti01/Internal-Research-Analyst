from typing import Callable

SYSTEM_PROMPT_ANALYST = """You are an internal research analyst. Use only the provided context and be concise. Always cite the source of each claim using the metadata 'source' if available. If the answer is not in the context, say you don't know and propose how to find it."""

SUMMARISE_PROMPT = lambda context, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Context:\n{context}\n\nPlease produce a concise summary that answers: {question}.\nProvide bullet points and list sources."}
]

COMPARE_PROMPT = lambda context_a, context_b, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Document A:\n{context_a}\n\nDocument B:\n{context_b}\n\nQuestion: {question}\n\nProvide a comparison and cite sources."}
]

SHORT_ANSWER_PROMPT = lambda context, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Context:\n{context}\n\nPlease provide a brief answer to: {question}.\nCite sources."}
]