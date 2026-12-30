# Banking & Financial Knowledge Assistant

An AI-powered knowledge assistant built using Retrieval-Augmented Generation (RAG) to answer banking and financial policy-related questions from uploaded PDF documents.

## Project Overview

The application allows employees to upload banking policy documents and ask questions in natural language. It retrieves relevant information from the uploaded documents and generates context-grounded answers using a Large Language Model.

The goal is to reduce manual document searching and make banking knowledge easier to access.

## Key Features

- PDF document ingestion and text extraction
- Text chunking with overlap
- Semantic embeddings using HuggingFace
- Vector storage and retrieval using ChromaDB
- RAG-based question answering using Groq LLM
- Retrieval relevance filtering
- Multiple PDF document uploads
- Document listing and deletion
- Duplicate upload detection and document version replacement
- Conversation history for follow-up questions
- Source document and page-level metadata tracking
- Streamlit-based user interface

## Architecture

```text
Banking Policy PDFs
        |
        v
   PDF Extraction
        |
        v
   Text Chunking
        |
        v
 HuggingFace Embeddings
        |
        v
      ChromaDB
        |
        v
    User Question
        |
        v
  Semantic Retrieval
        |
        v
 Relevance Filtering
        |
        v
 Retrieved Context + LLM
        |
        v
   Groq LLM Response
        |
        v
 Answer with Sources
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| LLM | Groq API |
| Framework / Components | LangChain |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Environment Management | Python Virtual Environment |

## Project Structure

```text
Banking-GenAI-Assistant/
│
├── app.py
├── create_sample_pdf.py
├── test_groq.py
│
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embedding_model.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag_pipeline.py
│   ├── document_ingestion.py
│   ├── document_manager.py
│   └── retrieval_test.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shashwatkhare06/banking-genai-assistant.git
cd banking-genai-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## Important Notes

- This project uses synthetic banking policy documents for learning and demonstration.
- It does not represent the official policies of any bank or financial institution.
- Answers depend on the quality and relevance of retrieved document content.
- The application is an educational prototype, not a production banking decision system.

## Future Enhancements

- Improved retrieval using hybrid search
- Reranking for better retrieval accuracy
- OCR support for scanned PDFs
- Persistent conversation history
- Authentication and role-based access
- Automated evaluation of RAG response quality

## Author

**Shashwat Khare**

GitHub: [Shashwatkhare06](https://github.com/Shashwatkhare06)