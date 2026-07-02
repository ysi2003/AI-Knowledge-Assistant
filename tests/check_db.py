import chromadb

client = chromadb.PersistentClient(path="db/chroma_db")

collection = client.get_collection("python_book")

print(f"Total Chunks : {collection.count()}")

data = collection.get()

sources = {}

for meta in data["metadatas"]:
    source = meta["source"]
    sources[source] = sources.get(source, 0) + 1

print("\nChunks per PDF\n")

for pdf, count in sources.items():
    print(f"{pdf} : {count}")