import streamlit as st
import os

UPLOAD_FOLDER = "uploads"


def upload_pdf():

    st.header("📂 Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if uploaded_file is None:
        return

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    save_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    # Prevent overwriting existing files
    if os.path.exists(save_path):
        st.info(f"📄 '{uploaded_file.name}' already exists.")
        return

    try:
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"'{uploaded_file.name}' uploaded successfully!")

    except Exception as e:
        st.error(f"Failed to upload file.\n\n{e}")