from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

_model = None


def get_model():
    """Load the embedding model once, then reuse it."""
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def embed_texts(texts):
    """Convert a list of texts into a list of vectors."""
    model = get_model()
    vectors = model.encode(texts, show_progress_bar=True)
    return vectors.tolist()