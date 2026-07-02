import streamlit as st

from ui.sidebar import sidebar
from ui.upload_page import upload_pdf
from ui.knowledge_page import knowledge_page
from ui.chat_page import chat_page


def main():

    st.set_page_config(
        page_title="AI Knowledge Assistant",
        page_icon="🤖",
        layout="wide"
    )

    sidebar()

    st.title("🤖 AI Knowledge Assistant")

    upload_pdf()

    knowledge_page()

    chat_page()


if __name__ == "__main__":
    main()