from src.generator import generate_answer

result = generate_answer("What is Dense Passage Retrieval?")
print("ANSWER:", result["answer"])
print("SOURCES:", result["sources"])