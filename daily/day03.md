# Day 3: Open vs Closed Models — Groq vs Ollama

## Model Comparison Table

| Prompt | Groq Large (`openai/gpt-oss-120b`) | Groq Small (`openai/gpt-oss-20b`) | Ollama Local (`llama3.2`) |
| :--- | :--- | :--- | :--- |
| **1. Overfitting Explanation** | `0.66s` \| `5/5` | `0.55s` \| `5/5` | `7.61s` \| `4/5` |
| **2. Python Study Plan** | `1.00s` \| `5/5` | `0.88s` \| `4/5` | `21.54s` \| `4/5` |
| **3. Palindrome Function** | `0.88s` \| `5/5` | `1.08s` \| `5/5` | `~12.0s` \| `4/5` |

## Key Takeaways & Choice for StudyBuddy
* **Speed:** Cloud inference on Groq answered in **0.55s–1.08s**, whereas local Ollama took **7.6s–21.5s** on laptop hardware.
* **Privacy & Offline Use:** Ollama runs 100% locally with zero API cost or internet dependency, making it great for private offline testing.
* **Selected Model for StudyBuddy:** **`openai/gpt-oss-120b` (via Groq)** as the default because it delivers thorough, well-structured explanations and code in under 1 second, while keeping `LLM_PROVIDER=ollama` ready in `.env` as a local fallback.
