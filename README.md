# RAG Project: Intelligent Document Assistant

A Python application that answers questions from a corpus of research papers
using Retrieval-Augmented Generation (RAG). It retrieves the most relevant
passages, sends them to an LLM, and returns an answer with its sources
(document and page).

**Module:** Prompt Engineering & Agentic IA, 5th year Computer Engineering

## Corpus

| File | Paper | Source |
|---|---|---|
| paper1.pdf | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.) | https://arxiv.org/abs/2005.11401 |
| paper2.pdf | Dense Passage Retrieval for Open-Domain Question Answering (Karpukhin et al.) | https://arxiv.org/abs/2004.04906 |
| paper3.pdf | REALM: Retrieval-Augmented Language Model Pre-Training (Guu et al.) | https://arxiv.org/abs/2002.08909 |

Note: only the first 15 pages of paper1 are used (appendix excluded).

## Pipeline

| Step | Implementation |
|---|---|
| Loading and parsing | PyMuPDF (`src/loader.py`) |
| Chunking and metadata | LangChain text splitter, 800 characters, 150 overlap (`src/chunker.py`) |
| Embeddings | Sentence Transformers, all-MiniLM-L6-v2 (`src/embedder.py`) |
| Indexing | ChromaDB, cosine similarity (`src/vectorstore.py`) |
| Retrieval | Top-k chunks (`src/retriever.py`) |
| Augmentation | Prompt with context and rules (`src/prompt.py`) |
| Generation | Ollama, llama3.1:8b (`src/generator.py`) |
| Interface | Streamlit (`app.py`) |

## Installation

1. Install Python 3.10 to 3.12 and [Ollama](https://ollama.com).
2. Download the LLM: `ollama pull llama3.1:8b`
3. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install the dependencies: `python -m pip install -r requirements.txt`

## Usage

1. Build the vector index (once): `python build_index.py`
2. Start the app: `python -m streamlit run app.py`
3. Open http://localhost:8501 and ask a question.

## Features

- Answer with sources (file and page)
- Diagnostic mode: shows the retrieved chunks and their scores
- "Not enough information" message when the corpus cannot answer
  (similarity threshold of 0.30)
- Session history

## Project structure

```
data/            PDF corpus
src/             pipeline code (loader, chunker, embedder, vectorstore, retriever, prompt, generator)
build_index.py   builds the vector store
app.py           Streamlit interface
requirements.txt dependencies
```

No API key is needed: the LLM runs locally with Ollama.
