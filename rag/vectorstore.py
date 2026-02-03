from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
import os
INDEX_DIR = "data/faiss_index"


def load_vectorstore():
    """
    Loads persisted FAISS vector store from disk.

    IMPORTANT:
    - Embeddings config MUST match the one used during indexing
    - Otherwise retrieval quality breaks
    """

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        base_url="https://openrouter.ai/api/v1",
        api_key= os.getenv("OPENAI_API_KEY")
    )

    return FAISS.load_local(
        INDEX_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
