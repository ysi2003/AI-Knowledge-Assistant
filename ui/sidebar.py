import streamlit as st
import chromadb
import os

UPLOAD_FOLDER = "uploads"
DB_PATH = "db/chroma_db"
COLLECTION_NAME = "python_book"


def sidebar():

    st.sidebar.title("📚 Knowledge Base")
    st.sidebar.caption("AI-powered RAG Assistant")

    # Count uploaded PDFs
    if os.path.exists(UPLOAD_FOLDER):
        pdf_count = len(
            [f for f in os.listdir(UPLOAD_FOLDER) if f.endswith(".pdf")]
        )
    else:
        pdf_count = 0

    # Count stored chunks
    try:
        client = chromadb.PersistentClient(path=DB_PATH)
        collection = client.get_collection(COLLECTION_NAME)
        chunk_count = collection.count()
    except Exception:
        chunk_count = 0

    st.sidebar.metric("📄 PDFs Uploaded", pdf_count)
    st.sidebar.metric("🧩 Total Chunks", chunk_count)

    st.sidebar.divider()

    st.sidebar.subheader("⚙️ Models")

    st.sidebar.write("**Embedding Model**")
    st.sidebar.write("all-MiniLM-L6-v2")

    st.sidebar.write("**LLM**")
    st.sidebar.write("TinyLlama")

    st.sidebar.write("**Vector Database**")
    st.sidebar.write("ChromaDB")