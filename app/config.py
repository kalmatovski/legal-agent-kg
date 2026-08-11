import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
LEGAL_RAG_API_URL = os.getenv("LEGAL_RAG_API_URL", "http://localhost:8000")