import streamlit as st

from embeddings.embedding_model import create_query_embedding
from db.retriever import search_documents
from models.llm import generate_answer


def chat_page():

    st.divider()

    st.header("💬 Chat with your Knowledge Base")

    question = st.text_input(
        "Ask a question about your uploaded documents"
    )

    if st.button("Ask", key="ask_button"):

        if not question.strip():
            st.info("No relevant information was found in the uploaded documents for your question.")
            return

        with st.spinner("Searching knowledge base..."):

            # Create embedding for the user query
            query_embedding = create_query_embedding(question)

            # Retrieve relevant documents, metadata, and similarity scores
            results, metadata, distances = search_documents(query_embedding)

            # If no relevant document is found
            if not distances or min(distances) > 1.2:
                st.warning("I couldn't find this information in the uploaded documents.\n\n"
                           "Try asking a question related to the PDFs you've uploaded.")
                return

            # Combine retrieved chunks into a single context
            context = "\n\n".join(results)

            # Generate answer using the LLM
            answer = generate_answer(context, question)

        st.success("Answer Generated!")

        # Display Answer
        st.subheader("Answer")
        st.write(answer)

        st.divider()

        # Display Sources
        st.subheader("Sources")

        for i, item in enumerate(metadata, start=1):

            source = item.get("source", "Unknown Document")
            chunk = item.get("chunk", "N/A")

            with st.expander(f"Source {i}"):

                st.write(f"**PDF:** {source}")
                st.write(f"**Chunk Number:** {chunk}")

        st.divider()

        # Display Retrieved Chunks
        st.subheader(" Retrieved Chunks")

        for i, chunk in enumerate(results, start=1):

            with st.expander(f"Chunk {i}"):

                st.write(chunk)