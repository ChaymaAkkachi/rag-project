import os
import streamlit as st
from src.generator import generate_answer, MODEL
from src.vectorstore import get_collection

st.set_page_config(page_title="Research Paper Assistant", page_icon="🔬", layout="wide")

# ---------------------------------------------------------------- style
# The colors are forced here, so the page looks the same in light or dark browsers.
# Palette: ink indigo #312E81 (titles), indigo #4F46E5 (accents), teal #0F6B62 (highlights),
# pale lavender #F4F5FF (background), white cards.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Newsreader:wght@500;600&display=swap');
:root { color-scheme: light; }
.stApp, [data-testid="stAppViewContainer"] { background: linear-gradient(180deg, #F4F5FF 0%, #E9F1FF 100%) !important; color: #1E1B4B; }
[data-testid="stHeader"], [data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: transparent !important; }
[data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer { display: none !important; }
[data-testid="stSidebar"] { background: #FFFFFF !important; border-right: 1px solid #DDE1FF; }
[data-testid="stSidebar"] label, [data-testid="stSidebar"] label *, [data-testid="stSidebar"] [data-testid="stWidgetLabel"] *, [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * { color: #1E1B4B !important; }
[data-testid="stSidebar"] [data-testid="stSliderThumbValue"], [data-testid="stSidebar"] [data-testid="stTickBarMin"], [data-testid="stSidebar"] [data-testid="stTickBarMax"] { color: #4F46E5 !important; }
.hero { background: #FFFFFF; border: 1px solid #C9CFFF; border-radius: 24px; padding: 30px 34px; text-align: center; box-shadow: 0 10px 30px rgba(49,46,129,0.08); max-width: 780px; margin: 8px auto 18px auto; }
.hero h1 { font-family: 'Newsreader', Georgia, serif; color: #312E81 !important; font-size: 2.2rem; font-weight: 600; margin: 12px 0 8px 0; padding: 0; }
.hero p { color: #5B6078 !important; margin: 0; font-size: 1rem; }
.badge { display: inline-block; background: #D9F2EE; color: #0F6B62 !important; border-radius: 999px; padding: 4px 14px; font-size: 0.8rem; font-weight: 600; }
.stat-row { display: flex; gap: 10px; margin-bottom: 6px; }
.stat { flex: 1; background: #EEF0FF; border: 1px solid #C9CFFF; border-radius: 14px; padding: 12px 6px; text-align: center; }
.stat b { display: block; font-size: 1.6rem; color: #3730A3 !important; font-family: 'Newsreader', Georgia, serif; }
.stat span { font-size: 0.8rem; color: #5B6078 !important; }
.side-label { font-size: 0.85rem; font-weight: 600; color: #4F46E5 !important; margin: 18px 0 4px 0; }
.hint { text-align: center; color: #5B6078 !important; font-size: 0.9rem; margin: 6px 0; }
.pill { display: inline-block; background: #E3E6FF; color: #312E81 !important; border-radius: 999px; padding: 3px 12px; font-size: 0.82rem; font-weight: 600; margin: 2px 6px 2px 0; }
.src-title { font-size: 0.85rem; font-weight: 600; color: #0F6B62 !important; margin: 10px 0 2px 0; }
.notice { background: #FFF6DD; border: 1px solid #F0D58A; color: #6B4E00 !important; border-radius: 12px; padding: 12px 16px; font-weight: 500; }
div.stButton > button { border-radius: 999px; border: 1px solid #C9CFFF; background: #FFFFFF !important; color: #312E81 !important; }
div.stButton > button p { color: #312E81 !important; }
div.stButton > button:hover { border-color: #4F46E5; background: #EEF0FF !important; }
div.stButton > button:hover p { color: #4F46E5 !important; }
[data-testid="stChatMessage"] { background: #FFFFFF !important; border: 1px solid #DDE1FF; border-radius: 18px; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { background: #EEF0FF !important; }
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li, [data-testid="stChatMessage"] strong { color: #1E1B4B !important; }
[data-testid="stChatMessageAvatarUser"], [data-testid="stChatMessageAvatarAssistant"] { background: #E3E6FF !important; }
[data-testid="stExpander"] { background: #FFFFFF !important; border: 1px solid #DDE1FF !important; border-radius: 12px; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary *, [data-testid="stExpander"] p, [data-testid="stExpander"] strong { color: #1E1B4B !important; }
[data-testid="stExpander"] details, [data-testid="stExpander"] summary { background: #F4F5FF !important; border-radius: 12px; }
[data-testid="stChatMessage"] > div[aria-hidden="true"] { background: #E3E6FF !important; }
[data-testid="stProgressBarTrack"] { background: #E3E6FF !important; }
[data-testid="stProgressBarTrack"] > div { background: #4F46E5 !important; }
[data-testid="stChatInput"] { border: 1px solid #C9CFFF !important; border-radius: 999px; box-shadow: 0 6px 20px rgba(49,46,129,0.08); }
[data-testid="stChatInput"], [data-testid="stChatInput"] div { background-color: #FFFFFF !important; }
[data-testid="stChatInput"] textarea { color: #1E1B4B !important; -webkit-text-fill-color: #1E1B4B !important; }
[data-testid="stChatInput"] textarea::placeholder { color: #7A80A0 !important; -webkit-text-fill-color: #7A80A0 !important; }
[data-testid="stSpinner"] * { color: #1E1B4B !important; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------- data
@st.cache_data
def get_stats():
    n_docs = len([f for f in os.listdir("data") if f.lower().endswith(".pdf")])
    try:
        n_chunks = get_collection().count()
    except Exception:
        n_chunks = 0
    return n_docs, n_chunks


if "history" not in st.session_state:
    st.session_state.history = []      # session history
if "pending" not in st.session_state:
    st.session_state.pending = None    # question chosen with a suggestion button

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    n_docs, n_chunks = get_stats()
    st.markdown(
        f'<div class="stat-row">'
        f'<div class="stat"><b>{n_docs}</b><span>documents</span></div>'
        f'<div class="stat"><b>{n_chunks}</b><span>chunks</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="side-label">Retrieval</div>', unsafe_allow_html=True)
    k = st.slider("Chunks sent to the model (Top-k)", min_value=1, max_value=8, value=4)

    st.markdown('<div class="side-label">Diagnostic</div>', unsafe_allow_html=True)
    diagnostic = st.toggle("Show retrieved chunks", value=False)

    st.markdown('<div class="side-label">Session</div>', unsafe_allow_html=True)
    if st.button("Clear history", use_container_width=True):
        st.session_state.history = []

    st.caption(f"LLM: {MODEL} (Ollama). Embeddings: all-MiniLM-L6-v2.")

# ---------------------------------------------------------------- header
st.markdown(
    '<div class="hero">'
    '<span class="badge">Retrieval-augmented answers</span>'
    '<h1>Research Paper Assistant</h1>'
    '<p>Ask about RAG, DPR and REALM. Every answer comes only from the indexed papers, '
    'with the file and page it was found on.</p>'
    '</div>',
    unsafe_allow_html=True,
)

# Suggestions (only while the conversation is empty)
if not st.session_state.history:
    st.markdown('<div class="hint">Not sure where to start? Try one of these.</div>', unsafe_allow_html=True)
    suggestions = [
        "What is Dense Passage Retrieval?",
        "What are RAG-Sequence and RAG-Token?",
        "What is REALM?",
    ]
    cols = st.columns(3)
    for col, text in zip(cols, suggestions):
        if col.button(text, use_container_width=True):
            st.session_state.pending = text

# ---------------------------------------------------------------- question
typed = st.chat_input("Ask a question about the papers...")
question = typed or st.session_state.pending
st.session_state.pending = None

if question and question.strip():
    with st.spinner("Searching the documents and writing the answer..."):
        result = generate_answer(question.strip(), k=k)
    st.session_state.history.append({"question": question.strip(), "result": result})

# ---------------------------------------------------------------- conversation
for item in st.session_state.history:
    result = item["result"]

    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(item["question"])

    with st.chat_message("assistant", avatar="🔬"):
        if result["answer"].startswith("Not enough information"):
            st.markdown(f'<div class="notice">{result["answer"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(result["answer"])

        if result["sources"]:
            pills = "".join(
                f'<span class="pill">{source}, p.{page}</span>' for source, page in result["sources"]
            )
            st.markdown(f'<div class="src-title">Sources</div>{pills}', unsafe_allow_html=True)

        if diagnostic:
            with st.expander("Retrieved chunks (diagnostic)"):
                for i, c in enumerate(result["chunks"], start=1):
                    st.markdown(f"**Chunk {i}**: {c['source']}, page {c['page']}, score {c['score']}")
                    st.progress(max(0.0, min(1.0, float(c["score"]))))
                    st.write(c["text"])