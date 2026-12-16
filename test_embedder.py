from src.loader import load_pdfs
from src.chunker import chunk_pages
from src.embedder import embed_texts

pages = load_pdfs("data")
chunks = chunk_pages(pages)

texts = [c["text"] for c in chunks]
vectors = embed_texts(texts)

print(f"Chunks: {len(chunks)} -> Vectors: {len(vectors)}")
print(f"Vector size: {len(vectors[0])} numbers")
print("First 5 numbers of vector 0:", [round(x, 3) for x in vectors[0][:5]])