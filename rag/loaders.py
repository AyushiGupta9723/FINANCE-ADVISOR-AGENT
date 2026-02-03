from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
import os
import dotenv
dotenv.load_dotenv()

PDF_FILES = [
    "data/policies/ELSS_Guidebook.pdf",
    "data/policies/Mutual_Fund-ELSS.pdf",
    "data/policies/Investment.pdf"
]

INDEX_DIR = "data/faiss_index"

def ingest_pdfs():
    documents = []

    print("🔹 Starting PDF ingestion...")

    for pdf_path in PDF_FILES:
        if not os.path.exists(pdf_path):
            print(f"❌ File not found: {pdf_path}")
            continue

        print(f"📄 Loading {pdf_path}")
        loader = PyPDFLoader(pdf_path)
        documents.extend(loader.load())

    if not documents:
        print("❌ No documents loaded. Stopping.")
        return

    print(f"✅ Loaded {len(documents)} pages")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)
    print(f"✂️ Split into {len(chunks)} chunks")

    embeddings = OpenAIEmbeddings(
        base_url="https://openrouter.ai/api/v1",
        model="text-embedding-3-small",
        api_key=os.getenv("OPENAI_API_KEY"),
        )

    vectorstore = FAISS.from_documents(chunks, embeddings)

    os.makedirs(INDEX_DIR, exist_ok=True)
    vectorstore.save_local(INDEX_DIR)

    print(f"✅ FAISS index saved to {INDEX_DIR}")

if __name__ == "__main__":
    ingest_pdfs()
