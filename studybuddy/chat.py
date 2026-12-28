

import os
from dotenv import load_dotenv
from groq import Groq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-120b"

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
    return [history[0]] + history[1:][-4:]


def chat(history, user_text):

    history.append(HumanMessage(content=user_text))

    messages = []

    for message in history:
        if isinstance(message, SystemMessage):
            role = "system"
        elif isinstance(message, HumanMessage):
            role = "user"
        else:
            role = "assistant"

        messages.append({
            "role": role,
            "content": message.content
        })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3
    )

    reply = AIMessage(
        content=response.choices[0].message.content
    )

    history.append(reply)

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
