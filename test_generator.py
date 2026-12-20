from src.generator import generate_answer

questions = [
    "What is Dense Passage Retrieval?",
    "What are RAG-Sequence and RAG-Token?",
    "What is the capital of Tunis?",
]

for q in questions:
    result = generate_answer(q)
    print("\n" + "=" * 70)
    print("QUESTION:", q)
    print("ANSWER:", result["answer"])
    print("SOURCES:", result["sources"])