
import chromadb

from langchain_huggingface import HuggingFaceEmbeddings


# 1. Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 2. Connect to ChromaDB
client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    name="banking_knowledge"
)


# 3. Questions for testing
test_questions = [
    "What is the minimum monthly salary required for a personal loan?",

    "What documents are required for a personal loan?",

    "What is the annual fee for a premium credit card?",

    "What is the interest rate for a home loan?"
]


# 4. Test retrieval relevance
for question in test_questions:

    query_embedding = embedding_model.embed_query(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2,
        include=["documents", "distances"]
    )

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    for i, document in enumerate(results["documents"][0]):

        distance = results["distances"][0][i]

        print("\nRetrieved Chunk:")
        print(document[:200])

        print("Distance:", round(distance, 4))
