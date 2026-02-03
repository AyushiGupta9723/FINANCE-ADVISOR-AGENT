from rag.retrievers import get_retriever
from langchain_openai import ChatOpenAI
import os
import json
import dotenv
dotenv.load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3,
    max_tokens=600
)

retriever = get_retriever()


def run_rag(state):
    query = state["user_input"]

    docs = retriever.get_relevant_documents(query)

    if not docs:
        state["response"] = (
            "I couldn’t find a reliable explanation in my knowledge base "
            "for this finance topic."
        )
        return state

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a professional financial advisor.

Answer the user's question using ONLY the context below.
If the answer is not in the context, say you are not sure.

Context:
{context}

User question:
{query}
"""

    response = llm.invoke(prompt)
    state["response"] = response.content.strip()

    return state
