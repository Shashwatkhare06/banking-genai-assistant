
import hashlib
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter



import hashlib
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def index_uploaded_pdfs(uploaded_files, collection, embedding_model):

    upload_folder = Path("data/banking_documents")
    upload_folder.mkdir(parents=True, exist_ok=True)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    indexed_files = []

    for uploaded_file in uploaded_files:

        filename = Path(uploaded_file.name).name
        file_bytes = uploaded_file.getvalue()

        # 1. Generate document fingerprint
        document_hash = hashlib.sha256(file_bytes).hexdigest()

        # 2. Check existing document
        existing_records = collection.get(
            where={"source": filename},
            include=["metadatas"]
        )

        existing_metadata = existing_records["metadatas"]

        if existing_metadata:

            existing_hash = existing_metadata[0].get(
                "document_hash"
            )

            has_page_numbers = all(
                metadata.get("page_number") is not None
                for metadata in existing_metadata
            )

            if (
                existing_hash == document_hash
                and has_page_numbers
            ):

                indexed_files.append({
                    "filename": filename,
                    "status": "Already indexed - skipped",
                    "total_chunks": len(existing_metadata)
                })

                continue

        # 3. Read PDF
        reader = PdfReader(BytesIO(file_bytes))

        all_chunks = []
        all_metadata = []

        # 4. Process each page separately
        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):

            page_text = page.extract_text()

            if not page_text or not page_text.strip():
                continue

            # 5. Split the current page into chunks
            page_chunks = text_splitter.split_text(page_text)

            for chunk in page_chunks:

                all_chunks.append(chunk)

                all_metadata.append({
                    "source": filename,
                    "page_number": page_number,
                    "document_hash": document_hash
                })

        if not all_chunks:

            raise ValueError(
                f"No readable text found in {filename}. "
                "Scanned PDFs may require OCR."
            )

        # 6. Generate embeddings
        embeddings = embedding_model.embed_documents(all_chunks)

        # 7. Remove previous version
        collection.delete(
            where={"source": filename}
        )

        # 8. Save PDF locally
        file_path = upload_folder / filename
        file_path.write_bytes(file_bytes)

        # 9. Create unique chunk IDs
        chunk_ids = [
            f"{document_hash}_{i}"
            for i in range(len(all_chunks))
        ]

        # 10. Store chunks and metadata
        for i, metadata in enumerate(all_metadata):
            metadata["chunk_number"] = i + 1

        collection.upsert(
            ids=chunk_ids,
            documents=all_chunks,
            embeddings=embeddings,
            metadatas=all_metadata
        )

        indexed_files.append({
            "filename": filename,
            "status": "Successfully indexed",
            "total_chunks": len(all_chunks)
        })

    return indexed_files
