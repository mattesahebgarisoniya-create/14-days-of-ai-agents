
import torch
import torch.nn.functional as F
import numpy as np

from transformers import AutoTokenizer, AutoModel
from itertools import combinations


# Six test sentences
sentences = [
    "Artificial intelligence helps computers perform intelligent tasks.",
    "Machine learning allows computers to learn from data.",
    "AI systems can understand and process human language.",
    "Cricket is a popular sport played with a bat and ball.",
    "Cooking requires ingredients, heat, and proper preparation.",
    "Plants need sunlight and water to grow."
]

# Load the Hugging Face model
model_name = "sentence-transformers/all-MiniLM-L6-v2"

print("Loading tokenizer and model...")

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)

model.eval()

print("Model loaded successfully!")


# Convert sentences into tokens
encoded = tokenizer(
    sentences,
    padding=True,
    truncation=True,
    return_tensors="pt"
)

# Generate token embeddings
with torch.no_grad():
    output = model(**encoded)

# Mean pooling
token_embeddings = output.last_hidden_state
attention_mask = encoded["attention_mask"]

mask = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()

sentence_embeddings = torch.sum(
    token_embeddings * mask, dim=1
) / torch.clamp(mask.sum(dim=1), min=1e-9)

# Normalize embeddings
sentence_embeddings = F.normalize(sentence_embeddings, p=2, dim=1)

# Convert to NumPy
vectors = sentence_embeddings.cpu().numpy()

print("\nTotal sentences:", len(sentences))
print("Total vectors:", len(vectors))
print("Vector dimensions:", vectors.shape[1])


# Calculate pairwise cosine similarity
print("\nCOSINE SIMILARITY SCORES\n")

for i, j in combinations(range(len(sentences)), 2):
    score = np.dot(vectors[i], vectors[j])

    print(f"Sentence {i+1} vs Sentence {j+1}: {score:.4f}")
    print(f"  {sentences[i]}")
    print(f"  {sentences[j]}")
    print()
