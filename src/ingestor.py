# src/ingestor.py
import arxiv
import time
from datetime import datetime, timezone

def fetch_arxiv_papers(start_date=None, max_retries=3, backoff_factor=2):
    """
    Fetches the latest papers from AI/ML categories with built-in 
    rate-limit (HTTP 429) handling and local date filtering.
    """
    query = "cat:cs.AI OR cat:cs.LG"
    
    search = arxiv.Search(
        query=query,
        max_results=5,  # Reduced batch size to stay under rate limits safely
        sort_by=arxiv.SortCriterion.SubmittedDate,
        sort_order=arxiv.SortOrder.Descending
    )
    
    parsed_papers = []
    retries = 0
    
    while retries <= max_retries:
        try:
            print(f"📡 Dispatching API query (Attempt {retries + 1}/{max_retries + 1})...")
            
            for result in search.results():
                if start_date and result.published < start_date:
                    break
                    
                raw_id = result.entry_id.split("/abs/")[-1]
                clean_id = raw_id.split("v")[0]
                
                parsed_papers.append({
                    "id": clean_id,
                    "title": result.title.replace("\n", " ").strip(),
                    "authors": ", ".join([author.name for author in result.authors]),
                    "abstract": result.summary.replace("\n", " ").strip(),
                    "arxiv_url": result.pdf_url,
                    "published_date": result.published.strftime("%Y-%m-%d %H:%M:%S")
                })
            
            # If loop finishes successfully, break out of the retry loop
            return parsed_papers

        except Exception as e:
            if "429" in str(e) or "Too Many Requests" in str(e):
                retries += 1
                if retries > max_retries:
                    print("❌ Max retries reached. arXiv rate limit is still active.")
                    raise e
                
                sleep_time = backoff_factor ** retries
                print(f"⚠️ Rate limited (429). Backing off. Waiting {sleep_time} seconds before retry...")
                time.sleep(sleep_time)
            else:
                print(f"❌ Unexpected error during API loop: {e}")
                raise e

    return parsed_papers