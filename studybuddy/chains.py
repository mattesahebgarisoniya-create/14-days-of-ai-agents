
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# Get the Groq LLM
llm = get_llm()


# STEP 1: Explanation Prompt Template
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI teacher. Explain topics to a {level} learner in under 120 words."
    ),
    (
        "human",
        "Explain {topic}."
    ),
])


# Explanation Chain
explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Revision Points Prompt Template
points_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly 3 short revision bullet points:\n\n{text}"
)


# Two-step Study Workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# TESTING
if __name__ == "__main__":

    print("\n===== EXPLAIN CHAIN =====")

    explanation = explain_chain.invoke({
        "level": "college",
        "topic": "Artificial Intelligence"
    })

    print(explanation)

    print("\n===== STUDY CHAIN =====")

    revision = study_chain.invoke({
        "level": "college",
        "topic": "Machine Learning"
    })

    print(revision)

    print("\n===== BATCH PROCESSING =====")

    topics = [
        {"level": "college", "topic": "Tokens"},
        {"level": "college", "topic": "Temperature"},
        {"level": "college", "topic": "Context Window"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print(f"\nTopic: {topic['topic']}")
        print(result)
        print("----------------------")
