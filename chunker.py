from config import CHUNK_OVERLAP, CHUNK_SIZE


def chunk(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Text ko size characters ke tukron mein kaatta hai, har tukra pichle se overlap karta hai."""
    if overlap >= size:
        # Warna loop kabhi khatam nahi hoga.
        raise ValueError("overlap must be smaller than size")

    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break  # text khatam, chhota duplicate tukra mat banao
        start += size - overlap
    return [c.strip() for c in chunks if c.strip()]