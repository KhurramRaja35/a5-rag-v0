import numpy as np

from config import EMBEDDING_MODEL

_model = None  # model ek hi baar load hota hai


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer  # der se import
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def embed(texts: list[str]) -> np.ndarray:
    """Texts ko vectors mein badalta hai. Har vector ki length 1 hoti hai,
    isliye cosine similarity sirf dot product ban jati hai."""
    vectors = _get_model().encode(texts, normalize_embeddings=True, show_progress_bar=False)
    return np.asarray(vectors, dtype="float32")