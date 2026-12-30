from studybuddy.kb import build_index, get_retriever

store = build_index(data_dir="data", persist_directory="./chroma_db")

questions = [
    "How are Large Language Models trained?",
    "How do embeddings measure similarity between sentences?",
    "Why do we use chunk overlap when splitting documents?",
    "How does RAG help reduce hallucinations?",
    "What is the difference between MMR and standard similarity search?",
]

print("\n=== 1. FIVE QUESTIONS CHECK ===")
for i, q in enumerate(questions, 1):
    print(f"\nQ{i}: {q}")
    results = store.similarity_search(q, k=2)
    for doc in results:
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A (txt file)")
        snippet = doc.page_content[:120].replace("\n", " ")
        print(f"  -> Source: {source} | Page: {page}")
        print(f"     Snippet: {snippet}...")

print("\n=== 2. COMPARING k=2 vs k=6 ===")
test_query = questions[3]
print("k=2 returned:", len(store.similarity_search(test_query, k=2)), "chunks")
print("k=6 returned:", len(store.similarity_search(test_query, k=6)), "chunks")

print("\n=== 3. COMPARING SIMILARITY vs MMR ===")
sim_retriever = get_retriever(search_type="similarity", k=3)
mmr_retriever = get_retriever(search_type="mmr", k=3)

print("Similarity results:")
for idx, doc in enumerate(sim_retriever.invoke(test_query), 1):
    print(f"  {idx}. {doc.page_content[:90].replace(chr(10), ' ')}...")

print("\nMMR results:")
for idx, doc in enumerate(mmr_retriever.invoke(test_query), 1):
    print(f"  {idx}. {doc.page_content[:90].replace(chr(10), ' ')}...")
