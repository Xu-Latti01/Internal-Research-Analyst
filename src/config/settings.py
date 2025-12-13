import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]

VECTORSTORE_PATH = os.getenv("VECTORSTORE_PATH", str(BASE_DIR / "vectorstore" / "chroma"))
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY",None)
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o-mini")
EMBED_MODEL = os.getenv("EMBED_MODEL", "text-embedding-3-small")

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 800))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
MAX_RESULTS = int(os.getenv("MAX_RESULTS", 5))