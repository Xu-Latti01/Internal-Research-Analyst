# Internal Research Analyst (RAG-based Document QA System)

An AI-powered internal research assistant that ingests long-form documents, embeds them into a vector database, and enables natural-language question answering. 

Built with FastAPI, LangChain, ChromaDB, and OpenAI embeddings.

# Setup
- Clone the repository
- cd into the folder
- Install dependencies:
  - pip install -r requirements.txt
- Create a .env file in the root directory and include:
  - OPENAI_API_KEY = "_"
  - EMBED_MODEL=embedding-3-large
  - VECTORSTORE_PATH=./vectorstore/chrome
- run python main.py ingest
- visit the website and begin asking!

# Author
Leo
Xu-Latti01
leoxulatti@gmail.com

# License
This project is for educational and research purposes
