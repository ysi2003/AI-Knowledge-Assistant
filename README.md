# AI Knowledge Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application built using Streamlit, ChromaDB, Sentence Transformers, and Ollama.

The application allows users to upload PDF documents, automatically build a searchable knowledge base, and ask questions whose answers are generated from the uploaded documents.

---

## Features

- Upload PDF documents
- Automatically update the knowledge base
- Semantic search using embeddings
- ChromaDB vector database
- Local LLM using TinyLlama (Ollama)
- Source document citation
- Chunk-level retrieval
- Duplicate PDF detection
- Error handling for invalid or empty PDFs

---

## Tech Stack

- Python
- Streamlit
- ChromaDB
- Sentence Transformers
- LangChain
- Ollama
- TinyLlama

---

## Project Structure

```
Project1/
│
├── db/
├── embeddings/
├── models/
├── tests/
├── ui/
├── uploads/
├── utils/
│
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Ollama and pull TinyLlama

```bash
ollama pull tinyllama
```

Run the application

```bash
streamlit run streamlit_app.py
```

---

## Workflow

1. Upload PDF documents.
2. Update the knowledge base.
3. Generate embeddings.
4. Store embeddings in ChromaDB.
5. Ask questions.
6. Retrieve relevant chunks.
7. Generate answers using TinyLlama.

---

## Example

Question

> What was the consolidated revenue in FY 2024–25?

Answer

> The consolidated revenue from operations decreased by 3.5% year-over-year to ₹168,824 crore.

---

## Future Improvements

- Support multiple LLMs
- Hybrid search
- OCR for scanned PDFs
- Conversation history
- Multi-user authentication
- Cloud deployment

---

## Author

Naveen Kumar

PGDM (Finance & Analytics)

Pune Institute of Business Management