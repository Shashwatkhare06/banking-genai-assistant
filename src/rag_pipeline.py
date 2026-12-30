
import os
import chromadb

from dotenv import load_dotenv
from groq import Groq
from langchain_huggingface import HuggingFaceEmbeddings


# 1. Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model_name = os.getenv("GROQ_MODEL")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from your .env file.")

if not model_name:
    raise ValueError("GROQ_MODEL is missing from your .env file.")


# 2. Initialize Groq client
groq_client = Groq(api_key=api_key)


# 3. Load embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Connect to ChromaDB
client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_collection(
    name="banking_knowledge"
)


# 5. Define the RAG function


def ask_banking_assistant(question, chat_history=None):

    # 1. Initialize empty history if not provided
    if chat_history is None:
        chat_history = []

    # 2. Convert question into embedding
    query_embedding = embedding_model.embed_query(question)

    # 3. Retrieve relevant document chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3,
        include=["documents", "metadatas", "distances"]
    )

    # 4. Set relevance threshold
    DISTANCE_THRESHOLD = 1.0

    retrieved_documents = results["documents"][0]
    retrieved_metadata = results["metadatas"][0]
    retrieved_distances = results["distances"][0]

    # 5. Filter irrelevant chunks
    relevant_context = []

    for document, metadata, distance in zip(
        retrieved_documents,
        retrieved_metadata,
        retrieved_distances
    ):

        if distance <= DISTANCE_THRESHOLD:

            relevant_context.append({
                "document": document,
                "metadata": metadata,
                "distance": distance
            })

    # 6. Check whether relevant information exists
    if not relevant_context:

        return (
            "Sorry, the information required to answer "
            "this question is not available in the "
            "provided banking documents.",
            []
        )

    # 7. Prepare retrieved context
    context_parts = []

    for item in relevant_context:

        context_parts.append(
            f"Source: {item['metadata']['source']}\n"
            f"Chunk: {item['metadata']['chunk_number']}\n"
            f"Content: {item['document']}"
        )

    context = "\n\n".join(context_parts)

    # 8. Prepare conversation messages
    messages = [
        {
            "role": "system",
            "content": f"""
You are a Banking Knowledge Assistant.

Answer employee questions using ONLY
the banking information provided below.

Instructions:
1. Do not invent or assume banking information.
2. Use conversation history to understand follow-up questions.
3. Resolve references such as "it", "this loan",
   and "that policy" using previous messages.
4. Answer only when supporting information is
   available in the retrieved context.
5. If information is missing, clearly say so.
6. Give simple and clear answers.
7. Mention the source document when appropriate.
8. These are synthetic learning documents,
   not actual bank-approved policies.

Retrieved Banking Context:

{context}
"""
        }
    ]

    # 9. Add previous conversation messages
    messages.extend(chat_history[-10:])

    # 10. Add current employee question
    messages.append({
        "role": "user",
        "content": question
    })

    # 11. Generate answer using Groq
    response = groq_client.chat.completions.create(
        model=model_name,
        messages=messages,
        temperature=0.2
    )

    answer = response.choices[0].message.content

    # 12. Return answer and sources
    sources = [
        item["metadata"]
        for item in relevant_context
    ]

    return answer, sources




# 6. Test the banking assistant
if __name__ == "__main__":

    question = (
    "What is the annual fee for a premium credit card?"
    )

    answer, sources = ask_banking_assistant(question)

    print("\n========== BANKING AI ASSISTANT ==========")

    print("\nQuestion:")
    print(question)

    print("\nGenerated Answer:")
    print(answer)

    print("\nRetrieved Sources:")

    for source in sources:
        print(
            f"- {source['source']} "
            f"(Chunk {source['chunk_number']})"
        )

    print("\nRAG pipeline executed successfully!")
