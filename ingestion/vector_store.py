import chromadb
from config.settings import settings

class VectorStore:
  """"ChromaDB-backed vector store for document chunks."""

  def __init__(self, collection_name: str = "research_docs"):
    self._client = chromadb.PersistentClient(path=settings.CHROMA_PATH)
    self._collection = self._client.get_or_create_collection(
      name=collection_name,
      metadata={"hnsw:space": "cosine"},
    )

  def add(
      self,
      ids: list[str],
      embeddings: list[list[float]],
      documents: list[str],
      metadatas: list[dict],
  ) -> None:
    self._collection.add(
      ids = ids,
      embeddings=embeddings,
      documents=documents,
      metadatas=metadatas,
    )

  def query(
      self, 
      query_embedding: list[float],
      top_k: int = 5,
  ) -> dict:
    return self._collection.query(
      query_embeddings=[query_embedding],
      n_results=top_k,
      include=["documents", "metadatas", "distances"],
    )

  def delete_by_doc_id(self, doc_id: str) -> int:
    results - self._collection.get(
      where={"doc_id": doc_id}, include=[]
    )
    ids = results["ids"]
    if ids:
      self._collection.delete(ids=ids)
    return len(ids)
  