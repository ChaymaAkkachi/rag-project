from src.retriever import retrieve
from src.prompt import build_messages

question = "What are RAG-Sequence and RAG-Token?"
chunks = retrieve(question, k=4)
messages = build_messages(question, chunks)

for m in messages:
    print(f" {m['role'].upper()} ")
    print(m["content"])
    print()