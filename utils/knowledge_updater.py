import os

from utils.pdf_reader import read_pdf
from utils.text_splitter import split_text
from embeddings.embedding_model import create_embeddings
from db.vector_store import store_embeddings

from utils.knowledge_manager import (
    is_processed,
    add_processed_file
)


def update_knowledge(folder_path):

    if not os.path.exists(folder_path):
        print(f"Folder '{folder_path}' does not exist.")
        return

    pdf_files = [
        file for file in os.listdir(folder_path)
        if file.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print("No PDF files found.")
        return

    processed = 0
    skipped = 0
    failed = 0

    print("\n========== Updating Knowledge Base ==========\n")

    for pdf in pdf_files:

        if is_processed(pdf):
            print(f"⏭ Skipping : {pdf}")
            skipped += 1
            continue

        try:
            print(f"Processing : {pdf}")

            path = os.path.join(folder_path, pdf)

            text = read_pdf(path)

            if not text.strip():
                raise ValueError("PDF contains no readable text.")

            chunks = split_text(text)

            embeddings = create_embeddings(chunks)

            store_embeddings(chunks, embeddings, pdf)

            add_processed_file(pdf)

            processed += 1

            print(f"Finished : {pdf}\n")

        except Exception as e:
            failed += 1
            print(f"Failed : {pdf}")
            print(f"Reason : {e}\n")

    print("=" * 45)
    print("Knowledge Base Update Complete")
    print("=" * 45)
    print(f"Processed : {processed}")
    print(f"Skipped   : {skipped}")
    print(f"Failed    : {failed}")
    print("=" * 45)