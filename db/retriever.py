import chromadb

client = chromadb.PersistentClient(path="db/chroma_db")

collection = client.get_collection("python_book")


def search_documents(query_embedding, n_results=5):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )

    return (
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    )