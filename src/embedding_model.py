
from langchain_huggingface import HuggingFaceEmbeddings

# Load the embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Sample banking sentences
sentences = [
    "The minimum monthly income for salaried loan applicants is Rs. 25,000.",
    "Applicants must provide their identity proof and address proof.",
    "The bank checks credit history before approving a loan."
]

# Convert sentences into embeddings
embeddings = embedding_model.embed_documents(sentences)

# Display results
print("Total sentences:", len(sentences))

for i, embedding in enumerate(embeddings):
    print(f"\nSentence {i + 1}: {sentences[i]}")
    print("Embedding dimensions:", len(embedding))
    print("First 5 numerical values:", embedding[:5])
