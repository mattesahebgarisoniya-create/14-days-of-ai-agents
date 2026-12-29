
import numpy as np
from itertools import combinations

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.loaders import load_all


# =================================
# PART 1: TEXT SPLITTING EXPERIMENT
# =================================

# Load all documents
docs = load_all("data")

print("Total documents:", len(docs))

# Test three chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print("\nChunk size:", size)
    print("Total chunks:", len(chunks))

    if chunks:
        print("First chunk:")
        print(chunks[0].page_content[:200])


# =================================
# PART 2: EMBEDDINGS EXPERIMENT
# =================================

sentences = [
    "Artificial intelligence helps computers perform intelligent tasks.",
    "Machine learning allows computers to learn from data.",
    "AI systems can understand and process human language.",
    "Cricket is a popular sport played with a bat and ball.",
    "Cooking requires ingredients, heat, and proper preparation.",
    "Plants need sunlight and water to grow."
]

# Load embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Convert sentences into vectors
vectors = emb.embed_documents(sentences)

print("\nTotal embeddings:", len(vectors))
print("Vector dimensions:", len(vectors[0]))


# Cosine similarity function
def cosine(x, y):
    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


# Compare every possible pair
print("\nCOSINE SIMILARITY RESULTS\n")

for i, j in combinations(range(len(sentences)), 2):

    score = cosine(
        np.array(vectors[i]),
        np.array(vectors[j])
    )

    print(f"Sentence {i+1} and {j+1}: {score:.4f}")
