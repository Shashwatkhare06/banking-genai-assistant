from pathlib import Path


DOCUMENT_FOLDER = Path("data/banking_documents")


def get_indexed_documents(collection):
    """
    Return each indexed PDF's name and number of stored chunks.
    """

    results = collection.get(include=["metadatas"])

    document_summary = {}

    for metadata in results["metadatas"]:
        filename = metadata.get("source")

        if filename:
            document_summary[filename] = (
                document_summary.get(filename, 0) + 1
            )

    documents = [
        {
            "filename": filename,
            "total_chunks": chunk_count
        }
        for filename, chunk_count in document_summary.items()
    ]

    return sorted(documents, key=lambda item: item["filename"].lower())


def delete_document(filename, collection):
    """
    Delete a PDF's chunks from ChromaDB and its saved local PDF.
    """

    safe_filename = Path(filename).name

    if not safe_filename or safe_filename != filename:
        raise ValueError("Invalid document filename.")

    # Remove all vector records belonging to this PDF.
    collection.delete(where={"source": safe_filename})

    # Remove the saved PDF, if it exists.
    file_path = DOCUMENT_FOLDER / safe_filename

    if file_path.exists() and file_path.is_file():
        file_path.unlink()

    return safe_filename