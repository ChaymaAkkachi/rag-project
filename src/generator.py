import re
import ollama
from src.retriever import retrieve
from src.prompt import build_messages

MODEL = "llama3.1:8b"
THRESHOLD = 0.30
NO_INFO = "Not enough information in the documents."


def generate_answer(question, k=4):
    """Full RAG: retrieve -> build prompt -> LLM -> answer + sources."""
    chunks = retrieve(question, k=k)

    # Safety check: if even the best chunk is not relevant, don't call the LLM
    best_score = chunks[0]["score"] if chunks else 0
    if best_score < THRESHOLD:
        return {"answer": NO_INFO, "sources": [], "chunks": chunks}

    response = ollama.chat(
        model=MODEL,
        messages=build_messages(question, chunks),
        options={"temperature": 0},   # 0 = stable, factual answers
    )
    answer = response["message"]["content"].strip()

    # Sources = only the (file, page) pairs the LLM cited in its answer
    if answer.startswith("Not enough information"):
        sources = []
    else:
        cited = set()
        # Find every bracket like [paper2.pdf, p.2, p.4]
        for bracket in re.findall(r"\[(paper\d+\.pdf[^\]]*)\]", answer):
            filename = re.match(r"paper\d+\.pdf", bracket).group()
            for page in re.findall(r"p\.\s*(\d+)", bracket):
                cited.add((filename, int(page)))
        sources = sorted(cited)
        if not sources:  # the model forgot to cite: fall back to all chunks
            sources = sorted({(c["source"], c["page"]) for c in chunks})

    return {"answer": answer, "sources": sources, "chunks": chunks}