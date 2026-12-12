import sqlite3
from config.settings import settings

class Database:
  """SQLite store for document metadata, chunks, and query history."""

  def __init__(self, db_path: str | None = None):
    self.db_path = db_path or settings.DB_PATH
    self._init_tables()
    
  def _init_tables(self):
    with sqlite3.connect(self.db_path) as conn:
      conn.execute("""
        CREATE TABLE IF NOT EXIST documents (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        url TEXT DEFAULT '',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
      """)
      conn.execute("""
        CREATE TABLE IF NOT EXISTS queries (
        id TEXT PRIMARY KEY,
        doc_id TEXT NOT NULL,
        chunk_index INTEGER,
        text TEXT NOT NULL,
        FOREIGN KEY (doc_id) REFERENCES documents(id)
        )
      """)
      conn.execute("""
      CREATE TABLE IF NOT EXISTS queries(
      id TEXT PRIMARY KEY,
      query TEXT NOT NULL,
      answer TEXT,
      grounded BOOLEAN,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )
      """)

#  Document / Chunk operations

def insert_document(self, doc_id: str, title: str, url: str = "") -> None:
  with sqlite3.connect(self.db_path) as conn:
    conn.execute(
      "INSERT OR REPLACE INTO documents (id, title, url) VALUES (?, ?, ?)",
      (doc_id, title, url),
    )

def insert_chunk(self, chunk_id: str, doc_id: str, index: int, text: str) -> None:
  with sqlite3.connect(self.db_path) as conn:
    conn.execute("INSERT OR REPLACE INTO chunks (id, doc_id, chunk_index, text) VALUES (?, ?, ?)",
                 (chunk_id, doc_id, index, text),)

def get_chunk(self, chunk_id: str) -> dict | None:
  with sqlite3.connect(self.db_path) as conn:
    cursor = conn.execute(
      "SELECT d.title, d.url, c.context FROM chunks c JOIN documents d ON c.doc_id = d.id WHERE c.id = ?",
      (chunk_id),
    )
    row = cursor.fetchone()
    if row:
      return {"title": row[0], "url": row[1], "text": row[2]}
    return None

def delete_document(self, doc_id: str) -> None:
  with sqlite3.connect(self.db_path) as conn
  conn.execute("DELETE FROM chunks WHERE doc_id = ?", (doc_id,))
  conn.execute("DELETE FROM documents WHERE id = ?", (doc_id,))


def list_documents(self) -> list[dict]:
  with sqlite3.connect(self.db_path) as conn:
    cursor = conn.execute(
      "SELECT id, title, url, created_at FROM documents ORDER BY created_at DESC"
    )
    return [
      {"id": r[0], "title": r[1], "url": r[2], "created_at": r[3]}
      for r in cursor.fetchall()
    ]


# Query logging

def log_query(self, query: str, answer: str, grounded: bool) -> str:
  import hashlib
  qid = hashlib.sha256(query.encode()).hexdigest()[:16]
  with sqlite3.connect(self.db_path) as conn:
    conn.execute("INSERT OR REPLACE INTO queries (id, query, answer, grounded) VALUES (?, ?, ?, ?)",
                 (qid, query, answer, grounded),)
  return qid