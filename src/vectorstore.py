import chromadb
from src.embedder import embed_texts

DB_PATH = "chroma_db"
COLLECTION_NAME = "rag_papers"


def get_collection():
    """Open (or create) the Chroma collection saved on disk."""
    client = chromadb.PersistentClient(path=DB_PATH)
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},   # compare vectors by cosine similarity
    )


def build_index(chunks):
    """Embed all chunks and store them in Chroma (rebuilds from scratch)."""
    client = chromadb.PersistentClient(path=DB_PATH)
    try:
        client.delete_collection(COLLECTION_NAME)   # avoid duplicates on re-run
    except Exception:
        pass
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    texts = [c["text"] for c in chunks]
    vectors = embed_texts(texts)

    collection.add(
        ids=[c["chunk_id"] for c in chunks],
        documents=texts,
        embeddings=vectors,
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )
    return collection