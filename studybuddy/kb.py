
import torch
import torch.nn.functional as F

from transformers import AutoTokenizer, AutoModel
from langchain_text_splitters import RecursiveCharacterTextSplitter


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
