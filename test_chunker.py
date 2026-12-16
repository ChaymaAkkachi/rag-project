from src.loader import load_pdfs
from src.chunker import chunk_pages

pages = load_pdfs("data")
chunks = chunk_pages(pages)

print(f"Pages: {len(pages)} -> Chunks: {len(chunks)}")

lengths = [len(c["text"]) for c in chunks]
print(f"Chunk length: min={min(lengths)}, max={max(lengths)}, avg={sum(lengths)//len(lengths)}")

print("\n--- Sample chunk ---")
c = chunks[5]
print("ID:", c["chunk_id"])
print("Source:", c["source"], "| Page:", c["page"])
print(c["text"])