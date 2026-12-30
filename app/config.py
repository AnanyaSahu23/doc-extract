import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("Gemini_Key")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.5-flash-lite")
