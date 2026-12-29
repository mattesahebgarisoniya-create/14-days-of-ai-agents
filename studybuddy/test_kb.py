
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

# Step 1: Load documents
docs = load_all("data")

print("Documents loaded:", len(docs))

# Step 2: Split documents
chunks = split_docs(docs)

print("Total chunks:", len(chunks))

if chunks:
    print("\nFirst chunk:")
    print(chunks[0].page_content[:200])

# Step 3: Generate embeddings
emb = get_embeddings()

texts = [
    "Artificial intelligence is interesting.",
    "Machine learning learns from data."
]

vectors = emb.embed_documents(texts)

print("\nEmbedding test successful!")
print("Total vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
