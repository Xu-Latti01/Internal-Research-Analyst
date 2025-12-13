from typing import Callable

SYSTEM_PROMPT_ANALYST = """You are an internal research analyst. Use only the provided context and be efficient and detailed."""

SUMMARISE_PROMPT = lambda context, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Context:\n{context}\n\nPlease produce a concise summary that answers: {question}.\n"}
]

COMPARE_PROMPT = lambda context_a, context_b, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Document A:\n{context_a}\n\nDocument B:\n{context_b}\n\nQuestion: {question}\n\nProvide a detailed comparison."}
]

SHORT_ANSWER_PROMPT = lambda context, question: [
    {"role": "system", "content": SYSTEM_PROMPT_ANALYST},
    {"role": "user", "content": f"Context:\n{context}\n\nPlease provide a brief answer to: {question}.\n"}
]