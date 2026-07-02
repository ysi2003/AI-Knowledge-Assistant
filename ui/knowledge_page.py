import streamlit as st
from utils.knowledge_updater import update_knowledge


def knowledge_page():

    st.divider()

    st.header("🔄 Update Knowledge Base")

    st.write(
        "Click the button below to process newly uploaded PDF documents "
        "and update the vector database."
    )

    if st.button("Update Knowledge Base", key="update_kb"):

        with st.spinner("Updating knowledge base..."):

            try:
                update_knowledge("uploads")

                st.success("✅ Knowledge Base updated successfully!")

            except Exception as e:

                st.error(f"Knowledge Base update failed.\n\n{e}")