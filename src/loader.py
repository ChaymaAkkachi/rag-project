import os
import re
import pymupdf

# Keep only the useful pages of a file (skip references/appendix)
MAX_PAGES = {"paper1.pdf": 15}


def clean_text(text):
    """Preprocessing: tidy the raw text extracted from a PDF page."""
    text = text.replace("-\n", "")        # rejoin words split at line end
    text = text.replace("\n", " ")        # line breaks -> spaces
    text = re.sub(r"\s+", " ", text)      # collapse multiple spaces
    return text.strip()


def load_pdfs(data_dir="data"):
    """Load all PDFs in data_dir. Returns a list of pages:
    {"text": ..., "source": "file.pdf", "page": 1}
    """
    pages = []
    for filename in sorted(os.listdir(data_dir)):
        if not filename.lower().endswith(".pdf"):
            continue
        path = os.path.join(data_dir, filename)
        doc = pymupdf.open(path)
        for page_number, page in enumerate(doc, start=1):
            # Stop at the page limit for this file (if one is defined)
            if filename in MAX_PAGES and page_number > MAX_PAGES[filename]:
                break
            text = clean_text(page.get_text())
            if len(text) < 50:            # skip empty or almost empty pages
                continue
            pages.append({"text": text, "source": filename, "page": page_number})
        doc.close()
    return pages