import streamlit as st
from src.generator import generate_answer

st.set_page_config(page_title="RAG Document Assistant", page_icon="📚")
st.title("📚 RAG Document Assistant")
st.caption("Ask questions about the papers: RAG, DPR and REALM.")

# Session history (kept while the page is open)
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar: options
with st.sidebar:
    st.header("Settings")
    k = st.slider("Number of chunks (Top-k)", min_value=1, max_value=8, value=4)
    diagnostic = st.checkbox("Diagnostic mode (show retrieved chunks)")
    if st.button("Clear history"):
        st.session_state.history = []

# Question form
question = st.text_input("Your question:")
if st.button("Ask") and question.strip():
    with st.spinner("Searching the documents and generating the answer..."):
        result = generate_answer(question, k=k)
    st.session_state.history.append({"question": question, "result": result})

# Show the exchanges, newest first
for item in reversed(st.session_state.history):
    result = item["result"]
    st.markdown("---")
    st.markdown(f"**🧑 Question:** {item['question']}")
    st.markdown(f"**🤖 Answer:** {result['answer']}")

    if result["sources"]:
        st.markdown("**Sources:**")
        for source, page in result["sources"]:
            st.markdown(f"- {source}, page {page}")

    if diagnostic:
        with st.expander("Retrieved chunks (diagnostic)"):
            for i, c in enumerate(result["chunks"], start=1):
                st.markdown(f"**Chunk {i}** | {c['source']} | p.{c['page']} | score = {c['score']}")
                st.write(c["text"])