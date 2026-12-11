class Chunker:
  """Splits text into overlapping chunks of a target size."""

  def __init__(self, chunk_size: int = 500, overlap: int = 50):
    self.chunk_size = chunk_size
    self.overlap = overlap

  def chunk(self, text: str) -> list[str]:
    if not text or not text.strip():
      return []

    words = text.split()
    chunks = list[str] = []
    current_chunk: list[str] = []

    for word in words:
      current_chunk.append(word)
      if len(" ".join(current_chunk)) >= self.chunk_size:
        chunks.append(" ".join(current_chunk))
        # Keep overlapping tail words
        overlap_text = " ".join(current_chunk[-self.overlap:].split())
        new_start = len(current_chunk) - current_chunk[::-1].index(word)

        # Rebuild overlap by counting back from the end
        overlap_words: list[str] = []
        for w in reversed(current_chunk):
          candidate = " ".join([w] + overlap_words)
          if len(candidate) > self.overlap:
            break
          overlap_words.insert(0, w)
        current_chunk = overlap_words

    if current_chunk:
      leftover = " ".join(current_chunk)
      if leftover not in chunks:
        chunks.append(leftover)

    return chunks 