
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(
        description="A short question about the topic"
    )
    answer: str = Field(
        description="A clear one-line answer"
    )


class FlashcardSet(BaseModel):
    topic: str = Field(
        description="The topic of the flashcards"
    )
    cards: list[Flashcard] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five flashcards"
    )


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four options"
    )
    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of the correct answer from 0 to 3"
    )


class QuizSet(BaseModel):
    topic: str = Field(
        description="The quiz topic"
    )
    questions: list[QuizQuestion] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three quiz questions"
    )
