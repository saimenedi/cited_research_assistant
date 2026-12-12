from pydantic import BaseModel

class IngestRequest(BaseModel):
  text: str
  title: str
  url: str = ""

class QueryRequest(BaseModel):
  query: str

class Source(BaseModel):
  number: int
  chunk_id: str
  title: str
  url: str
  text: str

class AnswerRequest(BaseModel):
  answer: str
  citations: list[Source]
  grounded: bool

