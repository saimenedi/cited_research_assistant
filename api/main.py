from fastapi import FastAPI, HTTPException
from ingestion.document_store import DocumentStore
from ingestion.vector_store import VectorStore
from ingestion.embedder import Embedder
from ingestion.chunker import Chunker
from retrieval.retriever import Retriever
from generation.llm_client import LLMClient
from verification.citation_verifier import CitationVerifier
from storage.database import Database
from api.schemas import IngestRequest, QueryRequest, AnswerRequest

# Initialize all components

db = Database()
vector_store = VectorStore() 
embedder = Embedder()
chunker = Chunker()
doc_store = DocumentStore(db, vector_store, embedder, chunker)
retriever = Retriever(embedder, vector_store)
llm  = LLMClient()

app = FastAPI(title="Cited Research Assistant")

@app.post("/ingest", response_model=dict)
def ingest(req: IngestRequest):
  try: 
    doc_id = doc_store.ingest_text(req.text, req.title, req.url)
    return {"doc_id": doc_id, "status": "ok"}
  except Exception as e:
    raise HTTPException(status_code=400, detail=str(e))
@app.get("/documents", response_model=list[dict]):
def list_documents():
  return db.list_documents()

@app.post("/query", response_model=AnswerResponse)
def query(req: QueryRequest):
  try:
    context_chunks = retriever.retrieve(req.query)
    if not context_chunks:
      return AnswerResponse(
        answer="I couldn't find any relevant information in my knowledge base.",
        citations=[],
        grounded=False,
      )
     context_str = "\n---\n".join(
            f"[{i+1}] (Source: {c['title']}"
            f"{', URL: ' + c['url'] if c['url'] else ''})"
            f"\n{c['text']}"
            for i, c in enumerate(context_chunks)
        )
    answer = llm.generate(context=context_str, query=req.query)

    # Verify citations
    citations = CitationVerifier.build_citations(answer, context_chunks)
    grounded = CitationVerifier.check_groundedness(answer, citations)

    # Log the query
    db.log_query(req.query, answer, grounded)

    return AnswerRequest(
      answer=answer,
      citations=[Source(**c) for c in citations],
      grounded=grounded,
    )
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))