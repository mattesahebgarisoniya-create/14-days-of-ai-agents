
## Embedding Experiment Results

- Model: sentence-transformers/all-MiniLM-L6-v2
- Total sentences: 6
- Total embedding vectors: 6
- Vector dimensions: 384
- Total similarity comparisons: 15

### Observations

1. Highest similarity: Sentence 1 vs Sentence 2 = 0.6368.
2. Lowest similarity: Sentence 1 vs Sentence 6 = 0.0440.
3. AI-related sentences generally showed higher similarity.
4. Cooking and plants showed a surprising similarity score of 0.2428.

### Conclusion

I successfully generated sentence embeddings using Hugging Face Transformers and PyTorch. I calculated cosine similarity using NumPy. Related AI sentences generally received higher similarity scores than unrelated sentences.

Note: I used direct Hugging Face Transformers with mean pooling because the Sentence Transformers import was blocked by Windows Application Control.
