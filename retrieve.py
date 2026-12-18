import json

import numpy as np

import config
from embedding import embed

_cache = {}


def load_index(index_dir=None):
    # Index ek hi baar disk se parha jata hai.
    index_dir = index_dir or config.INDEX_DIR
    key = str(index_dir)
    if key not in _cache:
        vectors = np.load(index_dir / "vectors.npy")
        records = json.loads((index_dir / "chunks.json").read_text(encoding="utf-8"))
        if len(vectors) != len(records):
            raise RuntimeError("Index is corrupted: rebuild it with `uv run index.py`.")
        _cache[key] = (vectors, records)
    return _cache[key]


def retrieve(question: str, k: int = config.TOP_K, index_dir=None) -> list[dict]:
    """Sawal ke sab se milte julte k chunks wapas deta hai (score ke saath)."""
    vectors, records = load_index(index_dir)
    q = embed([question])[0]           # sirf sawal embed hota hai, documents nahi
    scores = vectors @ q               # cosine similarity (vectors normalized hain)
    top = np.argsort(-scores)[:k]      # sab se zyada score pehle
    return [records[i] | {"score": float(scores[i])} for i in top]