
import streamlit as st

from src.rag_pipeline import (
    ask_banking_assistant,
    embedding_model,
    collection
)

from src.document_ingestion import index_uploaded_pdfs

from src.document_manager import (
    get_indexed_documents,
    delete_document
)


# Page configuration
st.set_page_config(
    page_title="Banking AI Assistant",
    page_icon="🏦",
    layout="centered"
)


# Application heading
st.title("🏦 Banking & Financial Knowledge Assistant")

st.write(
    "Ask questions about banking policies, "
    "loan eligibility and internal procedures."
)

st.info(
    "Answers are generated from the uploaded "
    "banking knowledge base."
)

# PDF upload section
st.sidebar.header("📂 Manage Banking Documents")

st.sidebar.divider()

st.sidebar.subheader("📚 Indexed Documents")

indexed_documents = get_indexed_documents(collection)

if indexed_documents:

    document_names = [
        document["filename"]
        for document in indexed_documents
    ]

    for document in indexed_documents:
        st.sidebar.write(
            f"📄 {document['filename']} — "
            f"{document['total_chunks']} chunks"
        )

    selected_document = st.sidebar.selectbox(
        "Select a document to remove",
        options=document_names,
        key="selected_document"
    )

    confirm_delete = st.sidebar.checkbox(
        "I confirm that I want to delete this document",
        key="confirm_delete"
    )

    if st.sidebar.button(
        "Delete Selected Document",
        disabled=not confirm_delete,
        key="delete_document_button"
    ):
        try:
            deleted_filename = delete_document(
                selected_document,
                collection
            )

            st.sidebar.success(
                f"{deleted_filename} deleted successfully."
            )

            st.rerun()

        except Exception as e:
            st.sidebar.error(f"Deletion failed: {e}")

else:
    st.sidebar.info("No documents are currently indexed.")

uploaded_files = st.sidebar.file_uploader(
    "Upload banking policy PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.sidebar.button("Process Documents"):

    if uploaded_files:

        with st.spinner("Processing banking documents..."):

            try:

                results = index_uploaded_pdfs(
                    uploaded_files,
                    collection,
                    embedding_model
                )

                st.sidebar.success(
                    "Documents indexed successfully!")

                for result in results:

                    st.sidebar.write(f"📄 {result['filename']}")

                    st.sidebar.write(f"Status: {result['status']}")

                    st.sidebar.write(f"Chunks: {result['total_chunks']}")

            except Exception as e:

                st.sidebar.error(
                    f"Document processing failed: {e}"
                )

    else:

        st.sidebar.warning(
            "Please upload at least one PDF."
        )


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept employee question
question = st.chat_input(
    "Ask a banking-related question..."
)


if question:

    # Display employee question
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)


    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Searching banking documents..."):

            try:

                chat_history = [
                    {
                        "role": message["role"],
                        "content": message["content"]
                    }
                    for message in st.session_state.messages[:-1]
                ]

                answer, sources = ask_banking_assistant(
                    question,
                    chat_history
                )

                st.markdown(answer)

                # Display source references
                with st.expander("View source documents"):

                    for source in sources:

                        st.write(
                            f"- {source['source']} "
                            f"(Chunk {source['chunk_number']})"
                        )

                # Save assistant response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:

                st.error(f"Something went wrong: {e}")
