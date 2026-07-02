import chromadb

client = chromadb.PersistentClient(path="db/chroma_db")

collection = client.get_or_create_collection(
    name="python_book"
)

BATCH_SIZE = 500


def store_embeddings(chunks, embeddings, source_file="Unknown"):

    for start in range(0, len(chunks), BATCH_SIZE):

        end = start + BATCH_SIZE

        batch_chunks = chunks[start:end]
        batch_embeddings = embeddings[start:end]

        ids = [
            f"{source_file}_{i}"
            for i in range(start, start + len(batch_chunks))
        ]

        metadata = [
            {"source": source_file,"chunk": i}
            for i in range(start, start + len(batch_chunks))]

        collection.add(
            ids=ids,
            documents=batch_chunks,
            embeddings=batch_embeddings.tolist(),
            metadatas=metadata)

    print("Embeddings stored successfully!")