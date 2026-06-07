# test_pull.py
from datetime import datetime, timedelta, timezone
from src.ingestor import fetch_arxiv_papers

def test_pipeline():
    print("🚀 Initializing live arXiv test pull...")
    
    # Calculate a 3-day lookback window in UTC
    current_time = datetime.now(timezone.utc)
    lookback_start = current_time - timedelta(days=1)
    
    print(f"📅 Target Window: Fetching papers submitted since {lookback_start.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print("📡 Connecting to arXiv API...")
    
    try:
        papers = fetch_arxiv_papers(start_date=lookback_start)
        
        print("\n--- Connection Results ---")
        print(f"✅ Success! Retrieved {len(papers)} papers matching criteria.")
        
        if len(papers) > 0:
            print("\n🔬 Sample Data (First 2 entries):")
            for idx, paper in enumerate(papers[:2]):
                print(f"\n[{idx + 1}] Title: {paper['title']}")
                print(f"    ID:    {paper['id']}")
                print(f"    Date:  {paper['published_date']}")
                print(f"    URL:   {paper['arxiv_url']}")
                print(f"    Authors: {paper['authors']}")
                print(f"    Abstract: {paper['abstract'][:150]}...")
        else:
            print("\nℹ️ The connection worked, but 0 papers were returned.")
            print("Note: If it's right after a weekend or holiday, arXiv's batch processing queue might be idle.")
            
    except Exception as e:
        print(f"\n❌ Pull failed. Error details: {e}")

if __name__ == "__main__":
    test_pipeline()