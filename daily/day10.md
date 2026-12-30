# Day 10 – Vector Stores and Retrievers

## 1. Five Questions & Retrieval Check
- **Source Document:** `data/ai_agents_notes.txt` (Page: N/A - text file)

1. **Q1:** How are Large Language Models trained?
   - **Matched Topic:** Topic 1: Large Language Models (LLMs) (self-supervised pre-training + RLHF)
   - **Right chunk returned?** Yes

2. **Q2:** How do embeddings measure similarity between sentences?
   - **Matched Topic:** Topic 2: Embeddings and Vector Representations (cosine similarity / Euclidean distance)
   - **Right chunk returned?** Yes

3. **Q3:** Why do we use chunk overlap when splitting documents?
   - **Matched Topic:** Topic 3: Chunking Strategies (keeps context across chunk boundaries)
   - **Right chunk returned?** Yes

4. **Q4:** How does RAG help reduce hallucinations?
   - **Matched Topic:** Topic 4: Vector Stores and Retrieval-Augmented Generation (grounds answers in retrieved study notes)
   - **Right chunk returned?** Yes

5. **Q5:** What is the difference between MMR and standard similarity search?
   - **Matched Topic:** Topic 5: Maximal Marginal Relevance (balances relevance with diversity)
   - **Right chunk returned?** Yes

**Result:** 5/5 questions returned the exact right passage.

## 2. Comparisons (`k=2` vs `k=6` & Similarity vs MMR)
- **`k=2` vs `k=6`:** `k=2` returns only the top 2 closest chunks (faster, less noise), whereas `k=6` pulls up to 6 chunks (broader context, though limited by total chunks in small documents).
- **Similarity vs MMR:** Standard `similarity` strictly picks the highest-scoring chunks even if they overlap, while `mmr` (Maximal Marginal Relevance) selects diverse chunks that cover different parts of the notes without repeating the same text.
