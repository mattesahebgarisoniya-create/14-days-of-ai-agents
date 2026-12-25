# Day 5 – Structured Output, Flashcards and Quiz Generator

**Date:** 25/12/2026

## What I Learned

- Understanding structured output in LangChain.
- Learning Pydantic models and data validation.
- Using `with_structured_output()` to generate structured AI responses.
- Understanding how to validate AI-generated data.

## What I Built

### 1. Flashcard Generator
- Generated exactly 5 Python Basics flashcards.
- Each flashcard contains a question and an answer.

### 2. Quiz Generator
- Generated 3 multiple-choice questions.
- Each question contains 4 options.
- Used `correct_index` to identify the correct answer.

### 3. Interactive Terminal Quiz
- Created `quiz_runner.py`.
- Accepted answers from the user.
- Checked answers and displayed the final score.

## Testing Results

- Flashcard generation: Successful.
- Quiz generation: Successful.
- Pydantic valid-data validation: Successful.
- Pydantic invalid-data validation: Successful.
- Terminal quiz score: 3/3 (100%).

## Files Created or Updated

- `studybuddy/schemas.py`
- `studybuddy/chains.py`
- `studybuddy/quiz_runner.py`
- `daily/day05.md`

## What I Learned from This Challenge

I learned how structured output helps AI generate data in a predefined format. I also understood how Pydantic validates data and how to build an interactive quiz application using Python and LangChain.

## Conclusion

Successfully completed Day 5 of the 14 Days of AI Agents Challenge by building a flashcard generator and an interactive quiz application using structured output and Pydantic validation.