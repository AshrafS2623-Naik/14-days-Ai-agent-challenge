
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import study_chain, make_flashcards


# Page setup
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

# Minimal styling
st.markdown("""
<style>
    .stApp {
        background: #171B26;
        color: #F4F5F7;
    }

    [data-testid="stSidebar"] {
        background: #202635;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2.5rem;
    }

    h1, h2, h3 {
        color: #F4F5F7 !important;
        letter-spacing: -0.5px;
    }

    .subtitle {
        color: #A9AFBE;
        font-size: 15px;
        margin-top: -10px;
    }

    .eyebrow {
        color: #B8F36B;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .stButton > button {
        border-radius: 9px;
        border: 1px solid #41495B;
        min-height: 42px;
        font-weight: 600;
    }

    .stButton > button[kind="primary"] {
        background: #B8F36B;
        color: #171B26;
        border: none;
    }

    .stTextInput input {
        border-radius: 9px;
    }

    [data-testid="stChatMessage"] {
        border: 1px solid #343B4B;
        border-radius: 12px;
        padding: 12px;
        background: #202635;
    }

    .stExpander {
        border: 1px solid #41495B;
        border-radius: 10px;
    }

    hr {
        border-color: #343B4B;
    }
</style>
""", unsafe_allow_html=True)


# Session state
if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# Sidebar
with st.sidebar:
    st.markdown("## 📚 studybuddy.")
    st.caption("A little space to learn better.")
    st.divider()

    st.markdown("### Study tools")

    topic = st.text_input(
        "What do you want to study?",
        placeholder="Try Machine Learning..."
    )

    level = st.selectbox(
        "Your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain topic", type="primary",
                 use_container_width=True):
        if topic.strip():
            try:
                with st.spinner("Breaking it down for you..."):
                    st.session_state.explanation = study_chain.invoke({
                        "topic": topic.strip(),
                        "level": level
                    })
                    st.session_state.flashcards = None
            except Exception as e:
                st.error(f"Couldn't generate explanation: {e}")
        else:
            st.warning("Enter a topic first.")

    if st.button("Make flashcards", use_container_width=True):
        if topic.strip():
            try:
                with st.spinner("Making your revision cards..."):
                    st.session_state.flashcards = make_flashcards(
                        topic.strip()
                    )
                    st.session_state.explanation = None
            except Exception as e:
                st.error(f"Couldn't create flashcards: {e}")
        else:
            st.warning("Enter a topic first.")

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.history = [SYSTEM_MESSAGE]
        st.rerun()

    st.caption("Made for curious minds.")


# Main workspace
st.markdown(
    '<p class="eyebrow">YOUR PERSONAL STUDY SPACE</p>',
    unsafe_allow_html=True
)

st.title("Learn something new today.")
st.markdown(
    '<p class="subtitle">Ask questions. Understand concepts. '
    'Revise smarter.</p>',
    unsafe_allow_html=True
)

st.divider()


# Explanation output
if st.session_state.explanation:
    st.markdown("### Your explanation")
    st.markdown(st.session_state.explanation)
    st.divider()


# Flashcard output
if st.session_state.flashcards:
    cards = st.session_state.flashcards

    st.markdown(f"### Revision cards · {cards.topic}")
    st.caption("Open a card to reveal its answer.")

    for number, card in enumerate(cards.cards, start=1):
        with st.expander(f"{number:02d}  ·  {card.question}"):
            st.write(card.answer)

    st.divider()


# Chat workspace
st.markdown("### Let's talk.")
st.caption("StudyBuddy is listening. What's on your mind?")

for message in st.session_state.history:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)


# Chat input
if prompt := st.chat_input("Ask me anything you're studying..."):
    with st.chat_message("user"):
        st.write(prompt)

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply, updated_history = chat(
                    st.session_state.history,
                    prompt
                )

                st.session_state.history = updated_history

            st.write(reply)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
