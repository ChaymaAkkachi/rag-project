from src.loader import load_pdfs
from src.chunker import chunk_pages

pages = load_pdfs("data")
chunks = chunk_pages(pages)
print(f"Pages: {len(pages)} -> Chunks: {len(chunks)}")

selection = chunks[:2]

for c in selection:
    print("\n Chunk ")
    print("ID:", c["chunk_id"])
    print("Source:", c["source"], "| Page:", c["page"])
    print("Text:", c["text"])