import argparse
import uvicorn
import sys
from src.ingestion.pipeline import run_ingestion_pipeline

def main():
    parser = argparse.ArgumentParser(description="Internal Research Analyst")
    parser.add_argument("command", choices=["ingest", "api"], help="Command to run")

    args = parser.parse_args()

    if args.command == "ingest":
        print("Running ingestion pipeline...")
        run_ingestion_pipeline()
        print("Ingestion complete.")
    
    elif args.command == "api":
        print("Starting API server...")

if __name__ == "__main__":
    uvicorn.run(
        "src.api.server:app",
        host="127.0.0.1",
        port = 8000,
        reload = True
    )