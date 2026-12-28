
import json
import os

from dotenv import load_dotenv
from groq import Groq
from studybuddy.schemas import FlashcardSet, QuizSet

# Groq setup
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-120b"


def ask_groq(prompt, temperature=0.3):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful AI study assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature
    )
    return response.choices[0].message.content


# DAY 4: EXPLANATION
def explain_topic(topic, level="college"):
    return ask_groq(
        f"Explain {topic} to a {level} learner in under 120 words."
    )


def revision_points(text):
    return ask_groq(
        f"Convert this explanation into exactly 3 short revision bullet points:\n\n{text}"
    )


def study_workflow(topic, level="college"):
    explanation = explain_topic(topic, level)
    revision = revision_points(explanation)
    return explanation, revision


# DAY 5: FLASHCARDS
def make_flashcards(topic):
    result = ask_groq(
        f"""
Create exactly 5 beginner-friendly flashcards about {topic}.

Return only valid JSON:
{{
    "topic": "{topic}",
    "cards": [
        {{"question": "Question", "answer": "Answer"}}
    ]
}}
"""
    )

    result = result.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    data = json.loads(result)
    return FlashcardSet.model_validate(data)


# DAY 5: QUIZ
def make_quiz(topic):
    result = ask_groq(
        f"""
Create exactly 3 beginner-friendly quiz questions about {topic}.
Each question must have exactly 4 options.

Return only valid JSON:
{{
    "topic": "{topic}",
    "questions": [
        {{
            "question": "Question",
            "options": ["A", "B", "C", "D"],
            "correct_index": 0
        }}
    ]
}}
"""
    )

    result = result.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    data = json.loads(result)
    return QuizSet.model_validate(data)


# DAY 8: STUFF SUMMARIZATION
def summarise_chain(text):
    max_chars = 16000
    limited_text = text[:max_chars]

    if len(text) > max_chars:
        print("Note: Long document shortened for Stuff summarization.")

    return ask_groq(
        f"""
Summarize the following document in simple English.
Include important concepts, definitions, and key points.

DOCUMENT:
{limited_text}
"""
    )


# DAY 8: MAP-REDUCE SUMMARIZATION
def map_reduce_summarise(text, chunk_size=3000):

    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    chunk_summaries = []

    for index, chunk in enumerate(chunks, start=1):
        print(f"Summarizing chunk {index}/{len(chunks)}...")

        summary = ask_groq(
            f"Summarize this part of the document. "
            f"Keep all important facts and concepts:\n\n{chunk}"
        )

        chunk_summaries.append(summary)

    combined_summaries = "\n\n".join(chunk_summaries)

    final_summary = ask_groq(
        "Combine these summaries into one clear, well-organized summary. "
        "Remove repeated points and preserve important information:\n\n"
        + combined_summaries
    )

    return final_summary
