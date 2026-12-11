from ingestion.embedder import Embedder
from ingestion.vector_store import VectorStore
from config.settings import settings

class Retriever:
  """Retrieves the top-k most relevant document chunks for a query."""

  def __init__(
      self,
      embedder: Embedder,
      vector_store: VectorStore,
      top_k: int | None = None,
      confidence_threshold: float | None = None,
  ):
    self.embedder = embedder
    self.vector_store = vector_store
    self.top_k = top_k or settings.TOP_K
    self.confidence_threshold = (
      confidence_threshold or settings.RETREIVAL_CONFIDENCE_THRESHOLD
    )

  def retrieve(self, query: str) -> list[dict]:
    query_embedding = self.embedder.encode_query(query)
    results = self.vector_store.query(query_embedding, top_k=self.top_k)

    hits: list[dict] = []
    for i in range(len(results["ids"][0])):
      distance = results["distances"][0][i]
      if distance is not None and distance > self.confidence_threshold:
        continue

      hits.append({
        "chunk_id": results["ids"][0][i],
        "title": results["metadatas"][0][i].get("title", "Unknown"),
        "url": results["metadatas"][0][i].get("url", ""),
        "text": results["documents"][0][i],
        "distance": distance,
      })

    return hits