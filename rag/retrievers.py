from langchain_openai import ChatOpenAI
import os
import dotenv
dotenv.load_dotenv()
from langchain.retrievers import MultiQueryRetriever
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from rag.vectorstore import load_vectorstore
 
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.2,
    max_tokens=600
)


def get_retriever():
    """
    Builds and returns a retriever over FAISS.
    """

    vectorstore = load_vectorstore()

    base_retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    retriever = MultiQueryRetriever.from_llm(
        retriever=base_retriever,
        llm=llm
    )

    return retriever
