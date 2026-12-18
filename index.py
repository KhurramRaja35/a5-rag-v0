import hashlib
import json
import sys

import numpy as np

import config
from chunker import chunk
from embedding import embed
from load import load_documents


def fingerprint(docs: list[dict]) -> str:
    # Documents ya settings badle to yeh badal jata hai, aur index dobara banta hai.
    h = hashlib.sha256()
    h.update(f"{config.EMBEDDING_MODEL}|{config.CHUNK_SIZE}|{config.CHUNK_OVERLAP}".encode())
    for d in docs:
        h.update(d["source"].encode("utf-8"))
        h.update(d["text"].encode("utf-8"))
    return h.hexdigest()


def build_index(docs_dir=None, index_dir=None) -> int:
    """Load, chunk, embed, save. Documents ek hi baar embed hote hain."""
    index_dir = index_dir or config.INDEX_DIR
    docs = load_documents(docs_dir)

    records = []
    for d in docs:
        pieces = chunk(d["text"])
        for j, piece in enumerate(pieces):
            records.append({"id": f"{d['source']}#{j}", "source": d["source"], "text": piece})
        print(f"{d['source']}: {len(pieces)} chunks", file=sys.stderr)

    vectors = embed([r["text"] for r in records])  # row i, records[i] ka hai
    index_dir.mkdir(parents=True, exist_ok=True)
    np.save(index_dir / "vectors.npy", vectors)
    (index_dir / "chunks.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")
    (index_dir / "meta.json").write_text(json.dumps({"fingerprint": fingerprint(docs)}), encoding="utf-8")
    print(f"Indexed {len(docs)} documents into {len(records)} chunks.", file=sys.stderr)
    return len(records)


def index_is_current(docs_dir=None, index_dir=None) -> bool:
    # Index maujood hai aur documents ke mutabiq hai?
    index_dir = index_dir or config.INDEX_DIR
    needed = [index_dir / n for n in ("vectors.npy", "chunks.json", "meta.json")]
    if not all(p.exists() for p in needed):
        return False
    saved = json.loads((index_dir / "meta.json").read_text(encoding="utf-8"))
    return saved.get("fingerprint") == fingerprint(load_documents(docs_dir))


def ensure_index(docs_dir=None, index_dir=None) -> None:
    if not index_is_current(docs_dir, index_dir):
        print("Index missing or out of date. Building it now...", file=sys.stderr)
        build_index(docs_dir, index_dir)


if __name__ == "__main__":
    build_index()