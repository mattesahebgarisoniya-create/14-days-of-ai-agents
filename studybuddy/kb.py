import torch
import torch.nn.functional as F

from transformers import AutoTokenizer, AutoModel
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from studybuddy.loaders import load_all


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(docs):
    """Split documents into smaller chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks


class LocalEmbeddings:
    """Generate embeddings using Hugging Face Transformers."""

    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.model = AutoModel.from_pretrained(MODEL_NAME)
        self.model.eval()

    def embed_documents(self, texts):
        """Generate embeddings for multiple texts."""

        encoded = self.tokenizer(
            texts,
            padding=True,
            truncation=True,
            return_tensors="pt"
        )

        with torch.no_grad():
            output = self.model(**encoded)

        token_embeddings = output.last_hidden_state
        attention_mask = encoded["attention_mask"]

        mask = attention_mask.unsqueeze(-1).expand(
            token_embeddings.size()
        ).float()

        embeddings = torch.sum(
            token_embeddings * mask, dim=1
        ) / torch.clamp(mask.sum(dim=1), min=1e-9)

        embeddings = F.normalize(embeddings, p=2, dim=1)

        return embeddings.cpu().tolist()

    def embed_query(self, text):
        """Generate an embedding for one query."""

        return self.embed_documents([text])[0]


def get_embeddings():
    """Return the local embedding model."""

    return LocalEmbeddings()


def build_index(data_dir="data", persist_directory="./chroma_db"):
    """Build or load the Chroma vector store without duplicating documents."""

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory,
    )

    # Only index documents if the store is currently empty
    if not store.get(limit=1)["ids"]:
        docs = load_all(data_dir)
        chunks = split_docs(docs)
        if chunks:
            store.add_documents(chunks)
            print(f"Indexed {len(chunks)} chunks into {persist_directory}.")
    else:
        print("Vector store already populated. Loaded existing index.")

    return store


def get_retriever(search_type="similarity", k=4, persist_directory="./chroma_db"):
    """Return a retriever object from the Chroma vector store."""

    store = build_index(persist_directory=persist_directory)
    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k},
    )
