from sentence_transformers import SentenceTransformer
from config.settings import settings

class Embedder:
  """Wraps the sentence-transformers model for embedding text and queries."""

  def __init__(self, model_name: str | None = None):
    self._model = SentenceTransformer(model_name or settings.EMBEDDING_MODEL)

    def encode_documents(self, texts: list[str]) -> list[list[float]]:
      return self._model.encode(texts, show_progress_bar=False).tolist()

    def encode_query(self, text: str) -> list[float]:
      return self._model.encode(texts, show_progress_bar=False).tolist()
    