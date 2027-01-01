Day 12: Introduction to n8n & Building My First Visual AI Workflow


Overview

Today I transitioned from writing Python LangChain pipelines to building visual, low-code AI workflows in n8n. I built a 4-node workflow that fetches a Wikipedia summary via a REST API, filters the JSON fields, and uses an LLM to generate 3 beginner-friendly StudyBuddy bullet points.

Core Concepts in My Own Words


1. Triggers

A Trigger is the starting point of any n8n workflow—it listens for an event and kicks off execution. Triggers can be manual (clicking "Execute workflow" during testing), scheduled (cron jobs), webhooks (incoming API requests), or chat messages.

2. Nodes

Nodes are the individual building blocks connected on the canvas. Each node performs one specific job—such as fetching data from an API (HTTP Request), transforming fields (Edit Fields), or calling an LLM (Basic LLM Chain).

3. JSON Items

In n8n, data flows from one node to the next as an array of JSON items. Every node receives structured JSON input from the previous node, processes it, and outputs a new array of JSON objects to the next step.

4. Expressions

Expressions ({{ ... }}) allow nodes to dynamically pull and transform values from earlier nodes instead of using hardcoded text. For example, I used {{ $json.title }} to extract the topic name and {{ $json.extract.slice(0, 800) }} to trim the Wikipedia summary cleanly before sending it to the LLM.

Workflow Summary

1. Manual Trigger -> Starts the workflow on click.
2. HTTP Request -> Calls Wikipedia's REST API (GET https://en.wikipedia.org/api/rest_v1/page/summary/Transformer_(deep_learning_architecture)).
3. Edit Fields (Set) -> Keeps only title and a trimmed 800-character summary.
4. Basic LLM Chain -> Summarizes the cleaned text into 3 concise StudyBuddy revision bullet points.
