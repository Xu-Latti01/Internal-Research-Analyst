from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from ..config.settings import OPENAI_API_KEY, CHAT_MODEL
from ..config.logger import get_logger
import os

logger = get_logger(__name__)

class LLM:
    def __init__(self, model_name: str = None, tempurature: float = 0.0):
        self.model_name = model_name or CHAT_MODEL
        self.temperature = tempurature
        api_key = OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
        if not api_key:
            logger.warning("No OPENAI_API_KEY provided. LLM may not work properly.")
        self.client = ChatOpenAI(model_name=self.model_name, temperature=self.temperature)

    def chat(self, messages: List[Dict[str, str]]) -> str:
        lc_messages = []
        for msg in messages:
            role = msg.get("role")
            content = msg.get("content")
            if role == "system":
                lc_messages.append(SystemMessage(content=content))
            elif role == "user":
                lc_messages.append(HumanMessage(content=content))
            elif role == "assistant":
                lc_messages.append(AIMessage(content=content))
        logger.info(f"Sending messages to LLM")
        response = self.client.generate([lc_messages])
        out = response.generations[0][0].text
        return out