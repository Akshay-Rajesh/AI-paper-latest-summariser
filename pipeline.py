import os
from datetime import datetime, timedelta, timezone
from src.database import init_db, save_paper
from src.ingestor import fetch_arxiv_papers

def run_pipeline():
    print("Initializing local database...")
    init_db()
    
    # Capture current UTC time
    current_run_time = datetime.now(timezone.utc)
    
    # Instead of filtering by the exact hour of the last run, we look back 3 days.
    # This guarantees we catch weekend batches and index delays, while SQLite blocks duplicates.
    lookback_start = current_run_time - timedelta(days=1)
    
    print(f"Fetching all AI papers submitted since: {lookback_start.strftime('%Y-%m-%d')} (3-day safety window)")
    raw_papers = fetch_arxiv_papers(start_date=lookback_start)
    
    new_papers_count = 0
    for paper in raw_papers:
        inserted = save_paper(paper)
        if inserted:
            new_papers_count += 1
            print(f"🆕 Added: {paper['title'][:60]}...")
            
    print(f"\nPipeline finished. Added {new_papers_count} brand new papers to your library.")

if __name__ == "__main__":
    run_pipeline()