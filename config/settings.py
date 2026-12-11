import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings:
  OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
  OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o")
  DB_PATH: str = os.getenv("DB_PATH", str(BASE_DIR / "research,.db"))
  CHROMA_PATH : str = os.getenv("CHROMA_PATH", str(BASE_DIR / "chroma_db"))
  EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
  CHUNK_SIZE: int = 500
  CHUNK_OVERLAP: int = 50
  TOP_K: int = 5
  RETREIVAL_CONFIDENCE_THRESHOLD: float = 0.7
  TEMPERATURE: float = 0.1

settings = Settings()