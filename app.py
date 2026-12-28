
import streamlit as st

from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import (
    explain_topic,
    revision_points,
    make_flashcards,
    summarise_chain,
    map_reduce_summarise
)
from studybuddy.loaders import load_all


# PAGE CONFIGURATION
st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.write("Your personal AI learning assistant!")

# SIDEBAR
st.sidebar.title("StudyBuddy Menu")

mode = st.sidebar.radio(
    "Choose a mode:",
    ["Chat", "Explain", "Flashcards", "Summarise My Notes"]
)


# CHAT MODE
if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    if "history" not in st.session_state:
        st.session_state.history = [SYSTEM_MESSAGE]

    for message in st.session_state.history[1:]:
        if message.type == "human":
            with st.chat_message("user"):
                st.write(message.content)
        else:
            with st.chat_message("assistant"):
                st.write(message.content)

    user_text = st.chat_input("Ask me anything...")

    if user_text:
        with st.chat_message("user"):
            st.write(user_text)

        with st.spinner("StudyBuddy is thinking..."):
            reply, updated_history = chat(
                st.session_state.history,
                user_text
            )
            st.session_state.history = updated_history

        with st.chat_message("assistant"):
            st.write(reply)


# EXPLAIN MODE
elif mode == "Explain":

    st.header("📖 Explain a Topic")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Artificial Intelligence"
    )

    level = st.selectbox(
        "Choose your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain", type="primary"):

        if topic.strip():

            with st.spinner("Preparing your explanation..."):
                explanation = explain_topic(topic, level)
                revision = revision_points(explanation)

            st.subheader("Explanation")
            st.write(explanation)

            st.subheader("Revision Points")
            st.write(revision)

        else:
            st.warning("Please enter a topic.")


# FLASHCARDS MODE
elif mode == "Flashcards":

    st.header("📝 Generate Flashcards")

    topic = st.text_input(
        "Enter a topic for flashcards",
        placeholder="Example: Python Programming"
    )

    if st.button("Generate Flashcards", type="primary"):

        if topic.strip():

            with st.spinner("Creating your flashcards..."):
                flashcard_set = make_flashcards(topic)

            st.subheader(f"Flashcards: {flashcard_set.topic}")

            for index, card in enumerate(
                flashcard_set.cards, start=1
            ):
                with st.expander(f"Card {index}: {card.question}"):
                    st.write("**Answer:**")
                    st.write(card.answer)

        else:
            st.warning("Please enter a topic.")


# DAY 8: SUMMARISE MY NOTES
elif mode == "Summarise My Notes":

    st.header("📚 Summarise My Notes")

    st.write(
        "Load your PDF and TXT study documents "
        "from the project's data folder."
    )

    if st.button("Summarise My Notes", type="primary"):

        try:
            with st.spinner("Loading your documents..."):
                documents = load_all("data")

            if not documents:
                st.warning("No PDF or TXT documents found in the data folder.")

            else:
                st.success(f"Loaded {len(documents)} document pages/files.")

                for index, document in enumerate(documents, start=1):

                    source = document.metadata.get("source", "Unknown")
                    doc_type = document.metadata.get("type", "Unknown")

                    st.subheader(f"Document {index}")
                    st.caption(f"Source: {source} | Type: {doc_type}")

                    with st.spinner(f"Summarising document {index}..."):

                        if doc_type == "pdf":
                            summary = map_reduce_summarise(
                                document.page_content
                            )
                        else:
                            summary = summarise_chain(
                                document.page_content
                            )

                    st.write(summary)
                    st.divider()

        except Exception as error:
            st.error(f"Something went wrong: {error}")
