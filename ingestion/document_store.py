import hashlib
from ingestion.chunker import Chunker
from ingestion.embedder import Embedder
from ingestion.vector_store import VectorStore
from storage.database import Database

class DocumentStore:
  """Orchestrates chunking, embedding, and persistence of documents."""

  def __init__(
      self, 
      db: Database,
      vector_store: VectorStore,
      embedder: Embedder,
      chunker: Chunker | None = None
  ):
    self.db = db
    self.vector_store = vector_store
    self.embedder = embedder
    self.chunker = chunker or Chunker()

  def ingest_text(
      self, 
      text: str,
      title: str,
      url: str = "",
      doc_id: str | None = None,
  ) -> str:
    doc_id = doc_id or hashlib.sha256(text.encode()).hexdigest()[:16]
    chunks = self.chunker.chunk(text)

    # Persist metadata in SQLite
    self.db.insert_document(doc_id, title, url)
    for idx, chunk in enumerate(chunks):
      chunk_id = f"{doc_id}_chunk_{idx}"
      self.db.insert_chunk(chunk_id, doc_id, idx, chunk)

    # Embed and store in vector store
    embeddings = self.embedder.encode_documents(chunks)
    self.vector_store.add(
      ids=[f"{doc_id}_chunk_{i}" for i in range(len(chunks))],
      embeddings=embeddings,
      documents=chunks,
      metadatas=[
        {"doc_id": doc_id, "title": title, "url": url}
        for _ in chunks
      ],
    )
    return doc_id

  def delete_document(self, doc_id: str) -> bool:
    self.vector_store.delete_by_doc_id(doc_id)
    self.db.delete_document(doc_id)
    return True