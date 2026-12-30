
import chromadb

from langchain_huggingface import HuggingFaceEmbeddings


# 1. Load the same embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 2. Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path="chroma_db"
)


# 3. Access the existing collection
collection = client.get_collection(
    name="banking_knowledge"
)


# 4. Write an employee question
query = "What is the minimum monthly salary required for a personal loan?"


# 5. Convert the question into an embedding
query_embedding = embedding_model.embed_query(query)


# 6. Search for the most relevant chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=2,
    include=["documents", "metadatas", "distances"]
)


# 7. Display retrieved information
print("\n========== SEMANTIC SEARCH RESULTS ==========")

print("\nEmployee Question:", query)

for i, document in enumerate(results["documents"][0]):

    print(f"\nRESULT {i + 1}")
    print("-" * 40)

    print("Retrieved Content:", document)

    print("Source:", results["metadatas"][0][i]["source"])

    print("Chunk Number:", results["metadatas"][0][i]["chunk_number"])

    print("Distance:", results["distances"][0][i])


print("\nSemantic search completed successfully!")
