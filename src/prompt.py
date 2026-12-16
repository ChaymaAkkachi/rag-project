SYSTEM_PROMPT = """You are a documentary assistant. Answer the question using ONLY the context provided.

Rules:
- If the context does not contain the answer, reply exactly: "Not enough information in the documents."
- Do not use outside knowledge and do not invent facts.
- Be clear and concise.
- Answer in the same language as the question.
- Give a complete answer (2 to 4 sentences) using ALL relevant chunks, not just the first one.
- After each fact, cite the source like this: [paper1.pdf, p.3]. Do not mention chunk numbers."""


def build_context(chunks):
    """Format the retrieved chunks as a numbered context block."""
    parts = []
    for i, c in enumerate(chunks, start=1):
        parts.append(f"[Chunk {i} | {c['source']}, p.{c['page']}]\n{c['text']}")
    return "\n\n".join(parts)


def build_messages(question, chunks):
    """Build the messages sent to the LLM: system instructions + context + question."""
    context = build_context(chunks)
    user_message = f"Context:\n{context}\n\nQuestion: {question}"
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]