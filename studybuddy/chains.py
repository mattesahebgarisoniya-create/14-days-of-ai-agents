
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Get the Groq LLM
llm = get_llm()


# =====================================
# DAY 4: EXPLANATION CHAIN
# =====================================

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI teacher. Explain topics "
        "to a {level} learner in under 120 words."
    ),
    (
        "human",
        "Explain {topic}."
    ),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# =====================================
# DAY 4: REVISION POINTS CHAIN
# =====================================

points_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short revision bullet points:\n\n{text}"
)


# Two-step Study Workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# =====================================
# DAY 5: FLASHCARD GENERATOR
# =====================================

def make_flashcards(topic):

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"""
        Create exactly 5 beginner-friendly flashcards
        about {topic}.

        Each flashcard must contain:
        - One short question
        - One clear one-line answer.
        """
    )

    return result


# =====================================
# DAY 5: QUIZ GENERATOR
# =====================================

def make_quiz(topic):

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly quiz questions
        about {topic}.

        Requirements:
        - Each question must have exactly 4 options.
        - correct_index must be between 0 and 3.
        - Ensure the correct answer matches the index.
        """
    )

    # Validate quiz questions
    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError(
                "Each question must have exactly 4 options."
            )

        if not 0 <= question.correct_index <= 3:
            raise ValueError(
                "Invalid correct answer index."
            )

    return result


# =====================================
# TESTING
# =====================================

if __name__ == "__main__":

    print("\n===== DAY 4: EXPLAIN CHAIN =====")

    explanation = explain_chain.invoke({
        "level": "college",
        "topic": "Artificial Intelligence"
    })

    print(explanation)


    print("\n===== DAY 4: STUDY CHAIN =====")

    revision = study_chain.invoke({
        "level": "college",
        "topic": "Machine Learning"
    })

    print(revision)


    print("\n===== DAY 4: BATCH PROCESSING =====")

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


    print("\n===== DAY 5: FLASHCARDS =====")

    flashcards = make_flashcards("Python Basics")

    for card in flashcards.cards:
        print("\nQ:", card.question)
        print("A:", card.answer)


    print("\n===== DAY 5: QUIZ QUESTIONS =====")

    quiz = make_quiz("Python Basics")

    for index, question in enumerate(
        quiz.questions, start=1
    ):
        print(f"\nQuestion {index}:")
        print(question.question)

        for option_index, option in enumerate(
            question.options, start=1
        ):
            print(f"{option_index}. {option}")

