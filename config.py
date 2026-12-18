import os
from pathlib import Path

from dotenv import load_dotenv

# Project ka root folder (jahan yeh file rakhi hai). Sab paths isi se bante hain.
ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")  # .env se keys load hoti hain, code mein nahi likhi jaati

DOCS_DIR = ROOT / "docs"      # aap ke 10+ documents yahan hain
INDEX_DIR = ROOT / "index"    # vectors aur chunks yahan save hote hain

EMBEDDING_MODEL = "all-MiniLM-L6-v2"   # free, laptop par chalta hai
CHUNK_SIZE = 800       # characters per chunk
CHUNK_OVERLAP = 150    # agle chunk mein pichle ke itne characters dobara aate hain
TOP_K = 5              # kitne chunks model ko dene hain
MIN_SCORE = 0.30       # isse kam score ka matlab: documents mein jawab nahi hai

GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def required_env(name: str) -> str:
    # Zaroori value. Na mile to saaf message ke saath ruk jao.
    value = os.getenv(name, "").strip()
    if not value or value.lower().startswith("replace"):
        raise RuntimeError(f"Missing configuration: set {name} in your .env file.")
    return value