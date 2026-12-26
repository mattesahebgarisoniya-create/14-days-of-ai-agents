
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly study assistant for beginners. "
        "Explain concepts in simple English. "
        "Encourage learners and be patient. "
        "Give practical examples. "
        "At the end of explanations, ask one check-your-understanding question."
    )
)


def trim_history(history):
    """Keep system message and last four messages."""

    system_message = history[0]
    recent_messages = history[1:][-4:]

    return [system_message] + recent_messages


def chat(history, user_text):

    llm = get_llm()

    # Add user message
    history.append(HumanMessage(content=user_text))

    # Send conversation history to LLM
    reply = llm.invoke(history)

    # Store AI response
    history.append(reply)

    # Keep system message and last four messages
    updated_history = trim_history(history)
    
    return reply.content, updated_history


if __name__ == "__main__":

    history = [SYSTEM_MESSAGE]

    print("\n===== Welcome to StudyBuddy =====")
    print("Type exit to stop.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower().strip() in {"exit", "quit"}:
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        if not user_text.strip():
            continue

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)
        print()
