from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_pages(pages, chunk_size=800, chunk_overlap=150):
    """Split each page into chunks and keep the metadata."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    chunks = []
    for p in pages:
        pieces = splitter.split_text(p["text"])
        for i, piece in enumerate(pieces):
            chunks.append({
                "text": piece,
                "source": p["source"],
                "page": p["page"],
                "chunk_id": f'{p["source"]}_p{p["page"]}_c{i}',
            })
    return chunks