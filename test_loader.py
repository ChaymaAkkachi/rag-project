from src.loader import load_pdfs

pages = load_pdfs("data")

print(f"Total pages loaded: {len(pages)}")

# Pages per document
counts = {}
for p in pages:
    counts[p["source"]] = counts.get(p["source"], 0) + 1
for source, n in counts.items():
    print(f"  {source}: {n} pages")

# Preview one page
sample = pages[2]
print("\n--- Sample ---")
print("Source:", sample["source"], "| Page:", sample["page"])
print(sample["text"][:500])