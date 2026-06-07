import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../data/papers.db")

def init_db():
    """Initializes the database and creates the papers table if it doesn't exist."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS papers (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            authors TEXT,
            abstract TEXT,
            arxiv_url TEXT,
            published_date TEXT,
            tldr TEXT,
            relevance_score REAL,
            is_read INTEGER DEFAULT 0,
            is_bookmarked INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def save_paper(paper_data):
    """Inserts a paper into the database. Ignores if ID already exists."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT OR IGNORE INTO papers (id, title, authors, abstract, arxiv_url, published_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            paper_data['id'],
            paper_data['title'],
            paper_data['authors'],
            paper_data['abstract'],
            paper_data['arxiv_url'],
            paper_data['published_date']
        ))
        conn.commit()
        return cursor.rowcount > 0  # Returns True if a new row was actually inserted
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False
    finally:
        conn.close()