
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.document_loader import load_pdf

# PDF location
pdf_path = "data/banking_documents/personal_loan_policy.pdf"

# Extract PDF text
text = load_pdf(pdf_path)

# Initialize text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
    separators=["\n\n", "\n", ". ", " ", ""]
)

# Divide text into chunks
chunks = text_splitter.split_text(text)

# Display results
print("\n========== DOCUMENT CHUNKS ==========\n")

for i, chunk in enumerate(chunks, start=1):

    print(f"CHUNK {i}")
    print("-" * 40)
    print(chunk)
    print(f"\nCharacters: {len(chunk)}")
    print()
    
print(f"Total chunks created: {len(chunks)}")
