import re 


class CitationVerifier:
  """Extracts, validates, and maps citation markers back to source chunks."""

  @staticmethod
  def extract_citation_indices(text: str) -> list[int]:
    """Pull all [n] references from the answer text."""
    return sorted(set(int(m) for m in re.findall(r"\[(\d+)\]", text)))

  @staticmethod
  def build_citations(
    answer: str,
    context_chunks: list[dict],
  ) -> list[dict]:
    """Map citation indices back to full source objects."""
    cited_indices = CitationVerifier.extract_citation_indices(answer)
    citations = []
    for idx in cited_indices:
      if 1 <= idx <= len(context_chunks):
        chunk = context_chunks[idx - 1]
        citations.append({
          "number": idx,
          "chunk_id": chunk["chunk_id"],
          "title": chunk["title"],
          "url": chunk["url"],
          "text": chunk["text"],
        })
    return citations

  @staticmethod
  def check_groundedness(answer: str, citations: list[dict]) -> bool:
    """A grounded answer has at least one valid citation."""
    return len(citations) > 0