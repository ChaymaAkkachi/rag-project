from src.loader import load_pdfs
from src.chunker import chunk_pages
from src.vectorstore import build_index

pages = load_pdfs("data")
chunks = chunk_pages(pages)
collection = build_index(chunks)

print(f"Indexed {collection.count()} chunks in Chroma.")