from embeddings.embedding_model import create_query_embedding
from db.retriever import search_documents
from models.llm import generate_answer

while True:

    question = input("\nAsk Question (type exit to quit): ")

    if question.lower() == "exit":
        break

    query_embedding = create_query_embedding(question)

    documents, metadata = search_documents(query_embedding)

    context = "\n\n".join(documents)

    answer = generate_answer(context, question)

    print("\nAnswer:\n")
    print(answer)

    print("\nSources:\n")

    shown = set()

    for item in metadata:

        source = item["source"]

        if source not in shown:
            print(f"- {source}")
            shown.add(source)