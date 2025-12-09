import streamlit as st
from pathlib import Path
from ..embeddings.vector_store import VectorStore
from ..embeddings.embedder import Embedder
from ..ingestion.pipeline import IngestionPipeline
from ..agent.analyst_agent import AnalystAgent
from ..config.logger import get_logger

logger = get_logger(__name__)

st.set_page_config(page_title="Research Analyst", layout="wide")

store = VectorStore()
embedder = Embedder()
ingester = IngestionPipeline(embedder, store)
agent = AnalystAgent(store)

DATA_DIR = Path.cwd() / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

st.title("Research Analyst")

with st.sidebar:
    st.header("Ingest Documents")
    uploaded = st.file_uploader("Upload PDF/DOCX/TXT", accept_multiple_files=True)
    namespace = st.text_input("Namespace", value="default")
    if st.button("Ingest"):
        if not uploaded:
            st.warning("Upload at least one file.")
        else:
            paths = []
            for file in uploaded:
                dest = DATA_DIR / file.name
                with dest.open("wb") as out:
                    out.write(file.read())
                paths.append(str(dest))
            ingester.ingest(paths, namespace=namespace)
            st.success(f"Ingested {len(paths)} files into namespace '{namespace}'")

st.header("Ask a Question")
query = st.text_input("Enter your question here:")
if st.button("Ask"):
    if not query:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Getting answer..."):
            answer = agent.answer_query(query)
            st.markdown("### Answer")
            st.write(answer)