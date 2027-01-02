# Day 13 – Building Your First AI Agent in n8n

**Date:** 02/01/2027

## Objective
Built my first autonomous AI Agent using n8n for the StudyBuddy project (v0.3).

## Concepts Learned
- Difference between Basic LLM Chain and AI Agent.
- Chat Trigger and AI Agent nodes.
- Chat Model using Groq.
- Simple Memory and session ID.
- Connecting tools to an AI Agent.
- System Message configuration.
- Inspecting workflow execution logs.

## Workflow Components
1. Chat Trigger
2. AI Agent
3. Groq Chat Model
4. Simple Memory
5. Wikipedia Tool
6. Calculator Tool

## StudyBuddy System Message

You are StudyBuddy, a friendly AI study assistant for beginners.

Rules:
1. Use the Wikipedia tool whenever you need background facts or dates.
2. Always use the Calculator tool for arithmetic instead of guessing.
3. Keep explanations clear, beginner-friendly and under 150 words.
4. End every explanation with one short check-your-understanding question.

## Test Results

### Test 1 – Chat Trigger
**Input:** Hi! Today I am studying attention mechanisms.

**Result:** StudyBuddy responded to the greeting and acknowledged the study topic.

### Test 2 – Wikipedia Tool
**Input:** Who introduced the Transformer paper and when?

**Result:** Identified the 2017 paper "Attention Is All You Need" and its authors, including Ashish Vaswani.

### Test 3 – Calculator Tool
**Input:** If an attention matrix is 512 by 512, how many cells is that?

**Expected calculation:** 512 × 512 = 262,144.

**Result:** StudyBuddy returned the correct answer.

### Test 4 – Simple Memory
**Input:** What topic did I say I am studying today?

**Result:** StudyBuddy correctly remembered attention mechanisms.

## Key Learnings
- An AI Agent can select tools based on the user's question.
- Memory helps maintain conversation context.
- Wikipedia can provide background information.
- Calculator can perform arithmetic.
- System Messages define the agent's behaviour.

## Project Outcome

Successfully created StudyBuddy v0.3 using n8n with a Chat Trigger, Groq Chat Model, Simple Memory, Wikipedia and Calculator tools.

**Status:** Day 13 completed (tool execution logs should also be verified).
