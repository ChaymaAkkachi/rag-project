from src.embedder import embed_texts
from src.vectorstore import get_collection


def retrieve(question, k=4):
    """Return the top-k chunks most similar to the question."""
    collection = get_collection()
    question_vector = embed_texts([question])[0]

    results = collection.query(
        query_embeddings=[question_vector],
        n_results=k,
    )

    chunks = []
    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]
        chunks.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "page": results["metadatas"][0][i]["page"],
            "score": round(1 - distance, 3),   # similarity: higher = more relevant
        })
    return chunks