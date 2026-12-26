
# DAY 6 - A Chatbot That Remembers

Date: 26/12/2026

## What I Learned

1. LLMs are stateless.
2. Chat history stores previous messages.
3. Conversation history must be sent with every LLM call.
4. Longer history consumes more tokens.
5. Trimming reduces conversation history.
6. System messages define chatbot personality.

## Project: StudyBuddy Chatbot

Created: studybuddy/chat.py

Features:
- Terminal-based chatbot.
- Conversation history management.
- StudyBuddy system persona.
- History trimming.
- Keeps system message and last four messages.

## Challenge Results

### Test 1: Without Trimming

I shared my name as Soniya and my exam date as January 15, 2027.

I then discussed Artificial Intelligence.

Observation:
StudyBuddy remembered my name and exam date because the complete conversation history was available.

### Test 2: With Trimming

I enabled history trimming and kept the system message and last four messages.

I discussed Artificial Intelligence, Machine Learning and Python programming.

Then I asked StudyBuddy to recall my name and exam date.

Observation:
StudyBuddy forgot my name and exam date because the older messages were removed.

## Key Learning

LLMs do not automatically remember previous conversations.
Conversation history must be sent with every request.

Trimming helps reduce token usage but can remove important information.

## Files Created

- studybuddy/chat.py
- daily/day06.md

## Conclusion

Successfully built a terminal-based chatbot using Python, LangChain and Groq.
