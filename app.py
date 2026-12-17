import streamlit as st
from pathlib import Path
from config import DEFAULT_SYSTEM_PROMPT
from agent import run_agent
from rag.retrieval import build_index, INDEX_PATH

BASE_DIR = Path(__file__).parent
DEFAULT_DOC = BASE_DIR / "data" / "UniGuide_Computer_Science_Student_Guide_Sample.docx"
UPLOAD_DIR = BASE_DIR / "data" / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="UniGuide", layout="centered")
st.title("UniGuide")
st.caption("Emma – Northstar University Academic Advisor")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT

with st.sidebar:
    st.header("Settings")
    if st.button("New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.session_state.system_prompt = st.text_area(
        "System prompt", value=st.session_state.system_prompt, height=220
    )
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.1)
    max_tokens = st.number_input("Maximum output tokens", 100, 4000, 800, 100)

    st.divider()
    st.subheader("Knowledge Base")
    uploaded_file = st.file_uploader("Upload university guide (DOCX)", type=["docx"])
    if uploaded_file and st.button("Process uploaded document", use_container_width=True):
        target = UPLOAD_DIR / Path(uploaded_file.name).name
        target.write_bytes(uploaded_file.getvalue())
        with st.spinner("Extracting, chunking and embedding document..."):
            build_index(target)
        st.success(f"Indexed: {uploaded_file.name}")

    if not INDEX_PATH.exists():
        if DEFAULT_DOC.exists():
            with st.spinner("Preparing the sample university guide..."):
                build_index(DEFAULT_DOC)
            st.success("Sample guide indexed.")
        else:
            st.warning("Upload a DOCX document to create the knowledge base.")
    elif uploaded_file is None:
        st.caption("Knowledge base index is ready.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask Emma an academic question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Emma is thinking..."):
                answer = run_agent(
                    st.session_state.messages,
                    st.session_state.system_prompt,
                    temperature,
                    int(max_tokens),
                )
            st.markdown(answer)
        except Exception as exc:
            answer = f"An error occurred: {exc}"
            st.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
