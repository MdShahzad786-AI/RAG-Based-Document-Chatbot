import html
import os
import tempfile
import time
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import InMemoryVectorStore
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ui_components import (
    ICONS,
    format_file_size,
    get_custom_css,
    render_citation_card,
    render_document_list,
    render_hero_left,
    render_hero_preview,
    render_how_it_works_and_support,
    render_navbar,
    render_not_found_card,
    render_system_status_card,
)

# ---------------------------------------------------------------------------
# Environment & API Key Configuration
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets.get("GOOGLE_API_KEY") or st.secrets.get("GEMINI_API_KEY")
    except Exception:
        pass

if not api_key:
    st.error(
        "API Key is missing. Please set GEMINI_API_KEY or GOOGLE_API_KEY "
        "in your Streamlit Cloud Secrets or local .env file."
    )
    st.stop()

os.environ["GOOGLE_API_KEY"] = api_key
os.environ["GEMINI_API_KEY"] = api_key

# Cached LLM & Embedding Clients (avoids re-initialization on reruns; thinking_budget=0 for fast responses)
@st.cache_resource
def get_llm(key: str):
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash",
        google_api_key=key,
        thinking_budget=0,
        temperature=0.2,
    )


@st.cache_resource
def get_embeddings(key: str):
    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=key,
    )


llm = get_llm(api_key)

NOT_FOUND_PHRASE = "The requested information was not found in the provided documents."


# ---------------------------------------------------------------------------
# RAG Pipeline: Document Loading, Splitting, Embedding, and Vector DB Storage
# ---------------------------------------------------------------------------
def documents_process(uploaded_files, status_callback=None):
    """Loads PDFs, splits into chunks, generates embeddings, and indexes in-memory."""
    all_chunks = []
    total_files = len(uploaded_files)

    for idx, uploaded_file in enumerate(uploaded_files, start=1):
        if status_callback:
            status_callback(
                "Extracting content",
                f"Extracting text from {uploaded_file.name} ({idx}/{total_files})...",
                idx / (total_files * 2),
            )

        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, uploaded_file.name)

        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getvalue())

        try:
            loader = PyPDFLoader(temp_path)
            docs = loader.load()

            for doc in docs:
                doc.metadata["source"] = uploaded_file.name

            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            chunks = splitter.split_documents(docs)
            all_chunks.extend(chunks)
        finally:
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except Exception:
                    pass

    if not all_chunks:
        return None

    if status_callback:
        status_callback(
            "Generating embeddings",
            f"Generating embeddings for {len(all_chunks)} document chunks...",
            0.55,
        )

    embeddings = get_embeddings(api_key)
    vector_db = InMemoryVectorStore(embedding=embeddings)

    batch_size = 50
    total_batches = (len(all_chunks) + batch_size - 1) // batch_size
    for batch_idx, i in enumerate(range(0, len(all_chunks), batch_size), start=1):
        batch = all_chunks[i : i + batch_size]
        if status_callback:
            progress = 0.55 + 0.40 * (batch_idx / total_batches)
            status_callback(
                "Indexing documents",
                f"Indexing batch {batch_idx} of {total_batches} into vector store...",
                progress,
            )
        vector_db.add_documents(batch)
        time.sleep(1)

    if status_callback:
        status_callback("Ready to chat", "All documents indexed successfully.", 1.0)

    return vector_db


def extract_text_content(content) -> str:
    """Extracts plain text from string or structured LLM response content."""
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        text_parts = []
        for part in content:
            if isinstance(part, dict) and part.get("type") == "text":
                text_parts.append(part.get("text", ""))
            elif isinstance(part, str):
                text_parts.append(part)
        return "".join(text_parts)
    return str(content)


def is_not_found_response(text: str) -> bool:
    """Checks whether the LLM response indicates information was not found."""
    normalized = text.strip().lower().rstrip(".")
    not_found_norm = NOT_FOUND_PHRASE.lower().rstrip(".")
    if normalized == not_found_norm:
        return True
    return len(normalized) < 140 and (
        "not found in the provided documents" in normalized
        or "not found in your uploaded documents" in normalized
        or "detail not found in given document" in normalized
    )


def render_sources_section(sources: list) -> None:
    """Renders grouped, deduplicated source citation cards."""
    if not sources:
        return
    st.markdown(
        f'<div class="edi-citations-wrap"><div class="edi-citations-label">{ICONS["book_open"]}<span>Sources</span></div></div>',
        unsafe_allow_html=True,
    )
    cols = st.columns(min(len(sources), 3))
    for idx, src in enumerate(sources):
        filename = src.get("source", "Unknown Document")
        pages_list = src.get("pages", [])
        if not pages_list and "page" in src:
            pages_list = [src["page"]]

        unique_pages = sorted(list(set(pages_list))) if pages_list else [1]
        if len(unique_pages) == 1:
            pages_str = f"Page {unique_pages[0]}"
        else:
            pages_str = "Pages " + ", ".join(map(str, unique_pages))

        with cols[idx % len(cols)]:
            st.markdown(render_citation_card(filename, pages_str), unsafe_allow_html=True)


def handle_user_query(query: str) -> None:
    """Runs similarity search and LLM generation for a user question."""
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching uploaded documents..."):
                documents = st.session_state.vector_db.similarity_search(query, k=4)

                context_parts = []
                for doc in documents:
                    src = doc.metadata.get("source", "Document")
                    pg = doc.metadata.get("page", 0) + 1
                    context_parts.append(f"[Source: {src} | Page: {pg}]\n{doc.page_content}")
                context = "\n\n".join(context_parts)

                prompt = f"""You are Enterprise Document Intelligence, a helpful and precise RAG assistant.
Use the provided document context below to answer the user's question accurately.
- Base your answer strictly on the provided context. Do not use external knowledge or invent facts.
- Even if the question is broad (e.g., asking for a summary, overview, or key concepts) or phrased casually, synthesize the answer from the relevant details in the provided context.
- ONLY if the provided context does not contain information relevant to answering the question, respond with this exact sentence and nothing else:
{NOT_FOUND_PHRASE}

Context:
{context}

Question:
{query}"""

            response_placeholder = st.empty()
            streamed_text = ""
            for chunk in llm.stream(prompt):
                chunk_text = extract_text_content(chunk.content)
                if chunk_text:
                    streamed_text += chunk_text
                    response_placeholder.markdown(streamed_text + "▌")

            ai_response = streamed_text.strip()
            not_found = is_not_found_response(ai_response) or not documents

            sources = []
            if not not_found:
                temp_sources = {}
                for doc in documents:
                    src_name = doc.metadata.get("source", "Unknown Document")
                    page_num = doc.metadata.get("page", 0) + 1
                    if src_name not in temp_sources:
                        temp_sources[src_name] = set()
                    temp_sources[src_name].add(page_num)

                for src_name, pages in temp_sources.items():
                    sources.append({"source": src_name, "pages": sorted(list(pages))})

            if not_found:
                response_placeholder.markdown(render_not_found_card(), unsafe_allow_html=True)
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": NOT_FOUND_PHRASE,
                        "sources": [],
                        "not_found": True,
                    }
                )
            else:
                response_placeholder.markdown(ai_response)
                render_sources_section(sources)
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": ai_response,
                        "sources": sources,
                        "not_found": False,
                    }
                )
        except Exception as exc:
            err_str = str(exc)
            if "RESOURCE_EXHAUSTED" in err_str or "429" in err_str or "quota" in err_str.lower():
                st.error(
                    "**Gemini API Quota Exceeded (429 RESOURCE_EXHAUSTED):** "
                    "Your Free Tier daily request limit (20 requests/day) has been reached. "
                    "Please update `GEMINI_API_KEY` in `.env` with a new key, wait for the daily quota reset, "
                    "or enable billing in Google AI Studio."
                )
            else:
                st.error(f"An error occurred while generating the answer: {exc}")


# ---------------------------------------------------------------------------
# Streamlit Page Config & CSS Injection
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Enterprise Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(get_custom_css(), unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------------------------
defaults = {
    "document_uploaded": False,
    "chat_active": False,
    "processing_complete": False,
    "processing_state": "Waiting to process",
    "vector_db": None,
    "messages": [],
    "original_filenames": [],
    "files_metadata": [],
    "pending_query": None,
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val


# ---------------------------------------------------------------------------
# Sidebar: Control Panel & Workspace
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:1.1rem;">
            <span style="color:#2563EB;display:inline-flex;">{ICONS["layers"]}</span>
            <span style="font-size:1.02rem;font-weight:700;color:#0F172A;">Workspace</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    vector_ready = st.session_state.vector_db is not None
    doc_count = len(st.session_state.original_filenames)

    st.markdown(
        render_system_status_card(
            engine_ready=bool(api_key),
            processing_state=st.session_state.processing_state,
            vector_ready=vector_ready,
            doc_count=doc_count,
        ),
        unsafe_allow_html=True,
    )

    if vector_ready and st.session_state.files_metadata:
        st.markdown(
            f'<div style="font-size:0.78rem;font-weight:700;text-transform:uppercase;letter-spacing:0.05em;color:#64748B;margin:0.75rem 0 0.5rem 0;">Indexed Documents ({doc_count})</div>',
            unsafe_allow_html=True,
        )
        for meta in st.session_state.files_metadata:
            safe_name = html.escape(meta["name"])
            size_str = format_file_size(meta["size"])
            st.markdown(
                f"""
                <div class="edi-sidebar-doc" title="{safe_name} ({size_str})">
                    <span style="color:#2563EB;display:inline-flex;flex-shrink:0;">{ICONS["file_text"]}</span>
                    <span class="edi-sidebar-doc-name">{safe_name}</span>
                    <span class="edi-badge badge-green" style="font-size:0.68rem;padding:2px 6px;">Ready</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)

        if st.session_state.chat_active:
            if st.button("New Conversation", type="secondary", use_container_width=True):
                st.session_state.messages = []
                st.session_state.pending_query = None
                st.rerun()

        if st.button("Clear & Reset Workspace", type="secondary", use_container_width=True):
            st.session_state.document_uploaded = False
            st.session_state.chat_active = False
            st.session_state.processing_complete = False
            st.session_state.processing_state = "Waiting to process"
            st.session_state.vector_db = None
            st.session_state.messages = []
            st.session_state.original_filenames = []
            st.session_state.files_metadata = []
            st.session_state.pending_query = None
            st.rerun()


# ---------------------------------------------------------------------------
# Top Navigation Bar
# ---------------------------------------------------------------------------
if st.session_state.vector_db is not None:
    nav_status, nav_dot = "Operational", "dot-green"
elif st.session_state.processing_state == "Processing failed":
    nav_status, nav_dot = "Error", "dot-red"
elif st.session_state.processing_state in (
    "Extracting content",
    "Generating embeddings",
    "Indexing documents",
):
    nav_status, nav_dot = "Processing", "dot-amber"
else:
    nav_status, nav_dot = "Standby", "dot-gray"

st.markdown(render_navbar(nav_status, nav_dot), unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# View 1: Landing Page & Document Upload Workspace
# ---------------------------------------------------------------------------
if not st.session_state.chat_active:
    hero_col1, hero_col2 = st.columns([1.15, 1], gap="large")
    with hero_col1:
        st.markdown(render_hero_left(), unsafe_allow_html=True)
    with hero_col2:
        st.markdown(render_hero_preview(), unsafe_allow_html=True)

    # Document Upload Workspace
    st.markdown(
        """
        <div id="workspace" class="edi-section-header">
            <h2 class="edi-section-title">Build Your Knowledge Workspace</h2>
            <p class="edi-section-desc">Upload your documents and let AI organize your knowledge into an intelligent, searchable workspace.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="edi-workspace-card">', unsafe_allow_html=True)
    uploaded_files = st.file_uploader(
        label="Drag and drop your PDF files here or browse files from your device",
        type=["pdf"],
        accept_multiple_files=True,
        help="Supported format: PDF. Maximum file size: 200 MB per file. Multiple documents supported.",
    )
    st.markdown(
        """
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:0.5rem;margin-top:0.5rem;font-size:0.78rem;color:#64748B;">
            <span>Supported format: <strong>PDF</strong> • Multiple document upload supported</span>
            <span>Maximum file size: <strong>200 MB</strong> per file</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if uploaded_files:
        current_meta = [{"name": f.name, "size": f.size} for f in uploaded_files]
        display_state = (
            st.session_state.processing_state
            if st.session_state.processing_complete
            else "Waiting to process"
        )
        st.markdown(render_document_list(current_meta, display_state), unsafe_allow_html=True)

        if not st.session_state.processing_complete:
            if st.button("Process Documents", type="primary", use_container_width=True):
                progress_bar = st.progress(0.05)
                stage_placeholder = st.empty()

                def update_progress(stage: str, detail: str, pct: float):
                    st.session_state.processing_state = stage
                    progress_bar.progress(min(max(pct, 0.0), 1.0))
                    stage_placeholder.info(
                        f"**{stage}** — {detail} ({len(uploaded_files)} document{'s' if len(uploaded_files) > 1 else ''})"
                    )

                try:
                    st.session_state.original_filenames = [f.name for f in uploaded_files]
                    st.session_state.files_metadata = current_meta
                    vector_db = documents_process(uploaded_files, status_callback=update_progress)

                    if vector_db:
                        st.session_state.vector_db = vector_db
                        st.session_state.document_uploaded = True
                        st.session_state.processing_complete = True
                        st.session_state.processing_state = "Ready to chat"
                        st.rerun()
                    else:
                        st.session_state.processing_state = "Processing failed"
                        stage_placeholder.error(
                            "Processing failed: No extractable text was found in the uploaded PDF(s)."
                        )
                except Exception as exc:
                    st.session_state.processing_state = "Processing failed"
                    stage_placeholder.error(f"Processing failed: {exc}")

    st.markdown("</div>", unsafe_allow_html=True)

    # Knowledge Processing Complete Panel
    if st.session_state.processing_complete and st.session_state.vector_db is not None:
        st.markdown(
            f"""
            <div class="edi-ready-card">
                <div class="edi-ready-title">
                    <span style="color:#16A34A;display:inline-flex;">{ICONS["check_circle"]}</span>
                    <span>Your Knowledge Base Is Ready</span>
                </div>
                <p class="edi-ready-desc">
                    Your documents ({len(st.session_state.original_filenames)} indexed) have been successfully processed. You can now ask questions and explore the information contained in them.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Start Asking Questions", type="primary"):
            st.session_state.chat_active = True
            st.rerun()

    st.markdown(render_how_it_works_and_support(), unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# View 2: AI Chat Workspace
# ---------------------------------------------------------------------------
if st.session_state.chat_active and st.session_state.vector_db is not None:
    files_str = ", ".join(st.session_state.original_filenames)
    if len(files_str) > 70:
        files_str = files_str[:67] + "..."

    st.markdown(
        f"""
        <div id="workspace" class="edi-chat-header">
            <div>
                <h2 style="margin:0;font-size:1.3rem;font-weight:700;color:#0F172A;">Ask Your Documents</h2>
                <p style="margin:0.2rem 0 0 0;font-size:0.88rem;color:#64748B;">
                    Get answers based exclusively on your uploaded documents.
                </p>
            </div>
            <div class="edi-badge badge-blue" title="{html.escape(', '.join(st.session_state.original_filenames))}">
                {ICONS["file_text"]}
                <span>{len(st.session_state.original_filenames)} Document{'s' if len(st.session_state.original_filenames) != 1 else ''} • {html.escape(files_str)}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Empty state & clickable suggestion prompts before first message
    if not st.session_state.messages:
        st.markdown(
            f"""
            <div class="edi-empty-chat">
                <div class="edi-empty-icon">{ICONS["sparkles"]}</div>
                <h3 style="margin:0 0 0.35rem 0;font-size:1.05rem;font-weight:700;color:#0F172A;">
                    Your documents are ready. What would you like to know?
                </h3>
                <p style="margin:0;font-size:0.88rem;color:#64748B;">
                    Select a suggested question below or type your own query in the composer.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        suggestions = [
            "Summarize the key points in this document.",
            "What are the main findings?",
            "Explain the important concepts.",
            "What are the key takeaways or recommendations?",
        ]
        s_col1, s_col2 = st.columns(2, gap="small")
        for idx, suggestion in enumerate(suggestions):
            target_col = s_col1 if idx % 2 == 0 else s_col2
            with target_col:
                if st.button(suggestion, key=f"suggestion_{idx}", type="secondary", use_container_width=True):
                    st.session_state.pending_query = suggestion
                    st.rerun()

    # Render conversation history
    for message in st.session_state.messages:
        role = message["role"]
        # Normalize legacy "ai" role if present in session state
        display_role = "assistant" if role in ("ai", "assistant") else "user"
        with st.chat_message(display_role):
            if display_role == "assistant" and message.get("not_found"):
                st.markdown(render_not_found_card(), unsafe_allow_html=True)
            else:
                st.markdown(message["content"])
                if display_role == "assistant" and message.get("sources"):
                    render_sources_section(message["sources"])

    # Handle clicked suggestion query
    if st.session_state.pending_query:
        queued_q = st.session_state.pending_query
        st.session_state.pending_query = None
        handle_user_query(queued_q)

    # Bottom Chat Input Composer
    user_query = st.chat_input("Ask anything about your uploaded documents...")
    if user_query:
        handle_user_query(user_query)
