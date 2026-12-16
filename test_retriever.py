from src.retriever import retrieve

questions = [
    "What is Dense Passage Retrieval?",
    "What are RAG-Sequence and RAG-Token?",
    "What is the capital of Japan?",   # not in the papers: useful test
]

for q in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", q)
    for r in retrieve(q, k=4):
        print(f"\n[{r['source']} | p.{r['page']} | score={r['score']}]")
        print(r["text"][:200] + "...")