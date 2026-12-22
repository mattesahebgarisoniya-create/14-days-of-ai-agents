
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Create LLM function
def get_llm(temperature=0.3):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key not found. Check your .env file.")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        api_key=api_key
    )

    return llm


# Main program: Compare Temperature 0 and Temperature 1
if __name__ == "__main__":

    question = "Explain Artificial Intelligence using a simple example."

    temperatures = [0, 1]

    for temp in temperatures:

        print(f"\n--- Temperature: {temp} ---")

        llm = get_llm(temperature=temp)

        reply = llm.invoke([
            ("system", "You are a helpful AI teacher."),
            ("human", question)
        ])

        print(reply.content)
