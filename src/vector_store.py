
import chromadb

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.document_loader import load_pdf


# 1. Load the banking PDF
pdf_path = "data/banking_documents/personal_loan_policy.pdf"

text = load_pdf(pdf_path)


# 2. Split the extracted text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
    separators=["\n\n", "\n", ". ", " ", ""]
)

chunks = text_splitter.split_text(text)


# 3. Load the embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Create local ChromaDB storage
client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="banking_knowledge"
)


# 5. Convert chunks into embeddings
embeddings = embedding_model.embed_documents(chunks)


# 6. Store chunks, embeddings and metadata
collection.upsert(
    ids=[f"personal_loan_chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings,
    metadatas=[
        {
            "source": "personal_loan_policy.pdf",
            "chunk_number": i + 1
        }
        for i in range(len(chunks))
    ]
)


# 7. Display storage information
print("\n========== CHROMADB STORAGE ==========")

print("Total chunks stored:", collection.count())

print("\nStored document sources:")

results = collection.get(
    include=["documents", "metadatas"]
)

for document, metadata in zip(
    results["documents"],
    results["metadatas"]
):
    print("\nChunk:", metadata["chunk_number"])
    print("Source:", metadata["source"])
    print("Content:", document[:120], "...")

print("\nVector database created successfully!")
