import argparse
import sys
from src.ingestion.pipeline import run_ingestion_pipeline
from src.api.server import start_api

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
        start_api()

if __name__ == "__main__":
    main()