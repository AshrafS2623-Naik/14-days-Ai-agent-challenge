import hashlib
import uuid
from pathlib import Path

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from studybuddy.chat import SYSTEM_MESSAGE, chat
from studybuddy.chains import make_flashcards, study_chain, summarise_documents
from studybuddy.loaders import load_all, load_uploaded_file, load_web_page
from studybuddy.rag import create_rag_chain, ask_notes


@st.cache_resource(show_spinner="Loading your notes and search index...")
def get_cached_rag_chain():
    """Create the document-grounded RAG chain once per app process."""
    return create_rag_chain(k=4)


# ------------------------------------------------------------
# Page configuration
# ------------------------------------------------------------

st.set_page_config(
    page_title="StudyBuddy | Your Study Space",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ------------------------------------------------------------
# StudyBuddy visual system: navy, lime, white, muted lavender
# ------------------------------------------------------------

st.markdown(
    """
    <style>
        :root {
            --sb-navy: #292D3A;
            --sb-sidebar: #222633;
            --sb-panel: #34394A;
            --sb-panel-deep: #252A37;
            --sb-lime: #B8F36B;
            --sb-white: #F7F8FA;
            --sb-muted: #A7ACBD;
            --sb-border: #484D60;
            --sb-lavender: #B9B5D8;
        }

        .stApp {
            background: var(--sb-navy);
            color: var(--sb-white);
        }

        [data-testid="stSidebar"] {
            background: var(--sb-sidebar);
            border-right: 1px solid var(--sb-border);
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.4rem;
        }

        .block-container {
            max-width: 1460px;
            padding-top: 2.1rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, h4 {
            color: var(--sb-white) !important;
            letter-spacing: -0.55px;
        }

        p, label, li {
            color: #E1E3EA;
        }

        .sb-brand {
            color: var(--sb-white);
            font-size: 25px;
            font-weight: 800;
            letter-spacing: -1.1px;
            line-height: 1.1;
        }

        .sb-brand span {
            color: var(--sb-lime);
        }

        .sb-kicker {
            color: var(--sb-lime);
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 8px;
        }

        .sb-subtitle {
            color: var(--sb-muted);
            font-size: 14px;
            line-height: 1.55;
            margin-top: -8px;
        }

        .sb-muted {
            color: var(--sb-muted);
            font-size: 12px;
        }

        .sb-selected {
            color: var(--sb-lime);
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1px;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--sb-border);
            border-radius: 13px;
        }

        .stButton > button {
            min-height: 40px;
            border-radius: 9px;
            border: 1px solid var(--sb-border);
            font-weight: 600;
            transition: border-color 0.18s ease, background 0.18s ease;
        }

        .stButton > button[kind="primary"] {
            background: var(--sb-lime);
            color: var(--sb-navy);
            border: 1px solid var(--sb-lime);
        }

        .stButton > button[kind="primary"]:hover {
            background: #CBFA91;
            border-color: #CBFA91;
            color: var(--sb-navy);
        }

        [data-testid="stSidebar"] .stButton > button {
            text-align: left;
            justify-content: flex-start;
            padding-left: 14px;
            min-height: 43px;
        }

        .stTextInput input,
        .stSelectbox div[data-baseweb="select"],
        .stTextArea textarea {
            border-radius: 9px;
        }

        [data-testid="stFileUploader"] {
            background: var(--sb-panel-deep);
            border: 1px dashed #777D92;
            border-radius: 12px;
            padding: 10px;
        }

        [data-testid="stChatMessage"] {
            background: var(--sb-panel);
            border: 1px solid var(--sb-border);
            border-radius: 12px;
            padding: 12px;
        }

        [data-testid="stExpander"] {
            background: var(--sb-panel);
            border: 1px solid var(--sb-border);
            border-radius: 10px;
        }

        [data-testid="stMetric"] {
            background: var(--sb-panel);
            border: 1px solid var(--sb-border);
            border-radius: 11px;
            padding: 12px;
        }

        [data-testid="stMetricValue"] {
            color: var(--sb-lime);
        }

        hr {
            border-color: var(--sb-border);
        }

        .stCaption, [data-testid="stCaptionContainer"] {
            color: var(--sb-muted) !important;
        }

        /* Keep the workspace calm and consistent on smaller screens. */
        @media (max-width: 900px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Session state
# ------------------------------------------------------------

if "active_page" not in st.session_state:
    st.session_state.active_page = "Chat"

if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]

if "rag_history" not in st.session_state:
    st.session_state.rag_history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "documents" not in st.session_state:
    st.session_state.documents = []

if "document_sources" not in st.session_state:
    st.session_state.document_sources = []

if "loaded_uploads" not in st.session_state:
    st.session_state.loaded_uploads = set()

if "selected_source_id" not in st.session_state:
    st.session_state.selected_source_id = None

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None

if "summary_source_id" not in st.session_state:
    st.session_state.summary_source_id = None

if "summary_method" not in st.session_state:
    st.session_state.summary_method = None


# ------------------------------------------------------------
# Shared helpers
# ------------------------------------------------------------

def register_source(name, source_type, documents):
    """Add loaded LangChain Documents to the current session."""
    if not documents:
        return 0

    source_id = uuid.uuid4().hex[:10]

    for document in documents:
        document.metadata["studybuddy_source_id"] = source_id
        document.metadata["display_source"] = name
        document.metadata["source_type"] = source_type

    st.session_state.documents.extend(documents)
    st.session_state.document_sources.append(
        {
            "id": source_id,
            "name": name,
            "type": source_type,
            "count": len(documents),
            "metadata": documents[0].metadata.copy(),
        }
    )

    st.session_state.selected_source_id = source_id
    st.session_state.document_summary = None
    st.session_state.summary_source_id = None
    st.session_state.summary_method = None

    return len(documents)


def render_page_header(section, heading, description):
    st.markdown(
        f'<div class="sb-kicker">{section}</div>',
        unsafe_allow_html=True,
    )
    st.title(heading)
    st.markdown(
        f'<div class="sb-subtitle">{description}</div>',
        unsafe_allow_html=True,
    )


def get_documents_for_source(source_id):
    return [
        document
        for document in st.session_state.documents
        if document.metadata.get("studybuddy_source_id") == source_id
    ]


# ------------------------------------------------------------
# Sidebar navigation
# ------------------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div class="sb-brand">studybuddy<span>.</span></div>',
        unsafe_allow_html=True,
    )
    st.caption("YOUR PERSONAL STUDY SPACE")
    st.divider()
    st.markdown("##### WORKSPACE")

    navigation = [
        ("Chat", "💬"),
        ("Ask my notes", "⌕"),
        ("Explain", "✦"),
        ("Flashcards", "▤"),
        ("Documents", "▣"),
    ]

    for label, icon in navigation:
        selected = st.session_state.active_page == label
        if st.button(
            f"{icon}   {label}",
            key=f"nav_{label.lower()}",
            type="primary" if selected else "secondary",
            use_container_width=True,
        ):
            st.session_state.active_page = label
            st.rerun()

    st.divider()
    st.markdown("##### QUICK INFO")
    st.caption("AI-powered learning companion")
    st.caption("Chat · Ask notes · Understand · Revise · Summarise")
    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.history = [SYSTEM_MESSAGE]
        st.session_state.rag_history = []
        st.rerun()

    st.markdown(
        '<div class="sb-muted">Built with curiosity.</div>',
        unsafe_allow_html=True,
    )

page = st.session_state.active_page


# ------------------------------------------------------------
# Chat workspace
# ------------------------------------------------------------

if page == "Chat":
    render_page_header(
        "YOUR STUDY COMPANION",
        "Let's talk.",
        "Ask questions, explore ideas and learn at your own pace.",
    )
    st.divider()

    for message in st.session_state.history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)
        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.write(message.content)

    if prompt := st.chat_input("What would you like to learn today?"):
        with st.chat_message("user"):
            st.write(prompt)

        try:
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    reply, updated_history = chat(
                        st.session_state.history,
                        prompt,
                    )
                    st.session_state.history = updated_history
                st.write(reply)
        except Exception as error:
            st.error(f"Something went wrong: {error}")


# ------------------------------------------------------------
# Ask my notes workspace: retrieval-augmented answers with sources
# ------------------------------------------------------------

elif page == "Ask my notes":
    render_page_header(
        "DOCUMENT-GROUNDED LEARNING",
        "Ask my notes.",
        "Ask questions about your study materials. StudyBuddy uses retrieved passages and shows where they came from.",
    )
    st.divider()

    st.info(
        "This mode currently searches the documents indexed from your project's "
        "data/ folder. Answers are grounded in those documents, not in the "
        "general knowledge of the language model. Text files do not have page numbers."
    )

    # Render the existing RAG conversation.
    for entry in st.session_state.rag_history:
        if entry["role"] == "user":
            with st.chat_message("user"):
                st.write(entry["content"])
        else:
            with st.chat_message("assistant"):
                st.markdown(entry["answer"])

                sources = entry.get("sources", [])
                if sources:
                    with st.expander("Sources used", expanded=False):
                        for source in sources:
                            source_name = str(source.get("source", "Unknown source"))
                            # Support both Windows and POSIX-style source paths.
                            display_name = source_name.replace("\\", "/").rsplit("/", 1)[-1]
                            st.markdown(
                                f"- **{display_name}** · {source.get('page_label', 'Page unavailable')}"
                            )
                elif "i don't know from these notes" not in entry["answer"].lower():
                    st.caption("No source passages were returned for this answer.")

    question = st.chat_input(
        "Ask a question about your notes...",
        key="rag_chat_input",
    )

    if question:
        st.session_state.rag_history.append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user"):
            st.write(question)

        try:
            with st.chat_message("assistant"):
                with st.spinner("Searching your notes and preparing an answer..."):
                    rag_chain = get_cached_rag_chain()
                    result = ask_notes(question, rag_chain)

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                if sources:
                    with st.expander("Sources used", expanded=True):
                        for source in sources:
                            source_name = str(source.get("source", "Unknown source"))
                            display_name = source_name.replace("\\", "/").rsplit("/", 1)[-1]
                            st.markdown(
                                f"- **{display_name}** · {source.get('page_label', 'Page unavailable')}"
                            )
                elif "i don't know from these notes" not in answer.lower():
                    st.caption("No source passages were returned for this answer.")

            st.session_state.rag_history.append({
                "role": "assistant",
                "answer": answer,
                "sources": sources,
            })

        except Exception as error:
            st.error(f"Unable to search your notes: {error}")



# ------------------------------------------------------------
# Explain workspace
# ------------------------------------------------------------

elif page == "Explain":
    render_page_header(
        "UNDERSTAND BETTER",
        "Make complex topics simple.",
        "Get a clear explanation and three focused revision points.",
    )
    st.divider()

    with st.container(border=True):
        topic = st.text_input(
            "What topic should we explore?",
            placeholder="e.g. Neural Networks, RAG, AI Agents",
            key="explain_topic",
        )
        level = st.selectbox(
            "Choose your learning level",
            ["Beginner", "Intermediate", "Advanced"],
            key="explain_level",
        )

        if st.button(
            "Generate explanation",
            type="primary",
            use_container_width=True,
        ):
            if not topic.strip():
                st.warning("Enter a topic first.")
            else:
                try:
                    with st.spinner("Preparing your explanation..."):
                        st.session_state.explanation = study_chain.invoke(
                            {"topic": topic.strip(), "level": level}
                        )
                except Exception as error:
                    st.error(f"Unable to explain this topic: {error}")

    if st.session_state.explanation:
        st.divider()
        st.markdown("### Your revision notes")
        st.markdown(st.session_state.explanation)


# ------------------------------------------------------------
# Flashcards workspace
# ------------------------------------------------------------

elif page == "Flashcards":
    render_page_header(
        "ACTIVE RECALL",
        "Revise smarter.",
        "Turn any topic into five quick revision cards.",
    )
    st.divider()

    topic = st.text_input(
        "Enter a topic",
        placeholder="e.g. Python Basics",
        key="flashcard_topic",
    )

    if st.button(
        "Create flashcards",
        type="primary",
        use_container_width=True,
    ):
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            try:
                with st.spinner("Creating your revision cards..."):
                    st.session_state.flashcards = make_flashcards(topic.strip())
            except Exception as error:
                st.error(f"Unable to create flashcards: {error}")

    cards = st.session_state.flashcards
    if cards:
        st.divider()
        st.markdown(f"### {cards.topic}")
        st.caption("Open a card to reveal its answer.")

        for number, card in enumerate(cards.cards, start=1):
            with st.expander(f"{number:02d}  ·  {card.question}"):
                st.write(card.answer)


# ------------------------------------------------------------
# Documents workspace: library in the centre, summary on right
# ------------------------------------------------------------

elif page == "Documents":
    render_page_header(
        "DOCUMENT INTELLIGENCE",
        "Documents",
        "Add the notes you're studying, then choose how StudyBuddy should read them. Summaries are generated only from the document you select.",
    )
    st.divider()

    sources = st.session_state.document_sources
    source_ids = [source["id"] for source in sources]

    if (
        st.session_state.selected_source_id not in source_ids
        and sources
    ):
        st.session_state.selected_source_id = sources[0]["id"]

    selected_source = next(
        (
            source
            for source in sources
            if source["id"] == st.session_state.selected_source_id
        ),
        None,
    )

    # Three visible regions: Streamlit sidebar, document workspace, summary panel.
    workspace_col, summary_col = st.columns([1.72, 1], gap="large")

    with workspace_col:
        st.markdown("### Add your study materials")
        st.caption("PDF and TXT files are supported. You can also import a public web page.")

        with st.container(border=True):
            uploaded_files = st.file_uploader(
                "Drop a PDF or TXT file here",
                type=["pdf", "txt"],
                accept_multiple_files=True,
                help="Select one or more PDF or TXT documents.",
                key="document_uploader",
            )

            if st.button(
                "Add selected files",
                type="primary",
                use_container_width=True,
                key="add_uploaded_documents",
            ):
                if not uploaded_files:
                    st.warning("Choose at least one file first.")
                else:
                    added = 0
                    try:
                        with st.spinner("Reading your files..."):
                            for uploaded_file in uploaded_files:
                                file_hash = hashlib.sha256(
                                    uploaded_file.getvalue()
                                ).hexdigest()

                                if file_hash in st.session_state.loaded_uploads:
                                    continue

                                loaded_docs = load_uploaded_file(uploaded_file)
                                if loaded_docs:
                                    added += register_source(
                                        uploaded_file.name,
                                        Path(uploaded_file.name).suffix[1:].upper(),
                                        loaded_docs,
                                    )
                                    st.session_state.loaded_uploads.add(file_hash)

                        if added:
                            st.success(f"Added {added} document pages / files.")
                        else:
                            st.info("Those files are already in your library, or contained no readable text.")
                    except Exception as error:
                        st.error(f"File loading failed: {error}")

        url_col, folder_col = st.columns([1.3, 1], gap="medium")

        with url_col:
            with st.container(border=True):
                st.markdown("#### Import a web page")
                web_url = st.text_input(
                    "Public web URL",
                    placeholder="https://example.com/article",
                    key="document_web_url",
                )
                if st.button(
                    "Add URL",
                    use_container_width=True,
                    key="add_web_document",
                ):
                    if not web_url.strip():
                        st.warning("Enter a URL first.")
                    else:
                        try:
                            with st.spinner("Reading the web page..."):
                                web_docs = load_web_page(web_url.strip())
                                if not web_docs or not any(
                                    doc.page_content.strip() for doc in web_docs
                                ):
                                    st.warning("No readable text was found on that page.")
                                else:
                                    title = web_docs[0].metadata.get("title") or web_url.strip()
                                    register_source(title, "WEB", web_docs)
                                    st.success("Web page added to your library.")
                        except Exception as error:
                            st.error(f"Web import failed: {error}")

        with folder_col:
            with st.container(border=True):
                st.markdown("#### Project folder")
                st.caption("Import PDF and TXT files from data/.")
                if st.button(
                    "Load data/ folder",
                    use_container_width=True,
                    key="load_project_folder",
                ):
                    try:
                        with st.spinner("Loading project documents..."):
                            local_docs = load_all("data")
                            grouped = {}
                            for document in local_docs:
                                source_path = document.metadata.get("source", "Unknown file")
                                grouped.setdefault(source_path, []).append(document)

                            existing_names = {
                                source["name"] for source in st.session_state.document_sources
                            }
                            added = 0
                            for source_path, group in grouped.items():
                                filename = Path(source_path).name
                                if filename in existing_names:
                                    continue
                                added += register_source(
                                    filename,
                                    Path(filename).suffix[1:].upper(),
                                    group,
                                )

                        st.success(f"Loaded {added} new document pages / files.")
                    except Exception as error:
                        st.error(f"Folder loading failed: {error}")

        st.markdown("### Your documents")
        current_sources = st.session_state.document_sources
        total_parts = len(st.session_state.documents)
        st.caption(f"{len(current_sources)} sources  ·  {total_parts} documents / pages")

        if not current_sources:
            st.info("Your library is empty. Upload a PDF or TXT file, add a web page, or load your data/ folder.")
        else:
            for source in current_sources:
                source_icon = {
                    "PDF": "📕",
                    "TXT": "📝",
                    "WEB": "🌐",
                }.get(source["type"], "📄")
                is_selected = source["id"] == st.session_state.selected_source_id

                with st.container(border=True):
                    name_col, count_col, action_col = st.columns([4.2, 1.5, 1.2])

                    with name_col:
                        st.markdown(f"**{source_icon}  {source['name']}**")
                        st.caption(f"{source['type']} · Ready")

                    with count_col:
                        st.caption(
                            f"{source['count']} page(s)"
                            if source["type"] == "PDF"
                            else f"{source['count']} document(s)"
                        )

                    with action_col:
                        if is_selected:
                            st.markdown('<div class="sb-selected">SELECTED</div>', unsafe_allow_html=True)
                        elif st.button(
                            "Select",
                            key=f"select_source_{source['id']}",
                            use_container_width=True,
                        ):
                            st.session_state.selected_source_id = source["id"]
                            st.rerun()

                    with st.expander("View metadata and extracted text"):
                        st.json(source["metadata"])
                        source_docs = get_documents_for_source(source["id"])
                        for index, document in enumerate(source_docs, start=1):
                            page_label = document.metadata.get("page_label", f"Part {index}")
                            st.markdown(f"**{page_label}**")
                            st.write(document.page_content[:700] or "No text extracted from this section.")

    # Right-hand summary panel
    with summary_col:
        with st.container(border=True):
            st.markdown("### Summary")

            if selected_source:
                st.markdown(f"**{selected_source['name']}**")
                st.caption(
                    f"{selected_source['type']} · {selected_source['count']} "
                    f"{'page(s)' if selected_source['type'] == 'PDF' else 'document(s)'}"
                )

                selected_docs = get_documents_for_source(selected_source["id"])
                char_count = sum(len(doc.page_content) for doc in selected_docs)

                st.divider()
                st.markdown("#### Method")

                method = st.radio(
                    "Summarisation method",
                    ["Stuff", "Map-Reduce"],
                    horizontal=True,
                    label_visibility="collapsed",
                    key="summary_method_choice",
                )
                method_key = "stuff" if method == "Stuff" else "map_reduce"

                if method == "Stuff":
                    st.caption("Reads the full document in one prompt. Best for short notes.")
                else:
                    st.caption("Summarises sections first, then combines them. Best for longer documents.")

                st.caption(f"{len(selected_docs)} part(s) · {char_count:,} extracted characters")

                if method_key == "stuff" and char_count > 20000:
                    st.warning("This is a long document. Stuff may exceed the model's context limit. Try Map-Reduce.")

                if st.button(
                    "Summarise my notes  →",
                    type="primary",
                    use_container_width=True,
                    key="summarise_selected_source",
                ):
                    if not selected_docs:
                        st.warning("No readable content is available for this source.")
                    else:
                        try:
                            with st.spinner("StudyBuddy is reading your document..."):
                                result = summarise_documents(
                                    selected_docs,
                                    method=method_key,
                                )
                            st.session_state.document_summary = result
                            st.session_state.summary_source_id = selected_source["id"]
                            st.session_state.summary_method = method
                        except Exception as error:
                            st.error(f"Summarisation failed: {error}")

                st.divider()
                st.markdown("#### Your summary")

                if (
                    st.session_state.document_summary
                    and st.session_state.summary_source_id == selected_source["id"]
                ):
                    st.caption(f"Generated with {st.session_state.summary_method}")
                    st.markdown(st.session_state.document_summary)
                    st.download_button(
                        "Download summary",
                        data=st.session_state.document_summary,
                        file_name="studybuddy_summary.md",
                        mime="text/markdown",
                        use_container_width=True,
                        key="download_document_summary",
                    )
                else:
                    st.info("No summary yet. Choose a method and select ‘Summarise my notes’ to get five key points.")
            else:
                st.markdown("#### No document selected")
                st.caption("Add a document to your library. Your summary will appear here.")
                st.info("Ready when you are.")
