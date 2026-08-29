from .pdf_service import extract_text_from_pdf
from .chunk_service import create_chunks
from .embedding_service import generate_embeddings
from .vector_service import add_to_vector_store


def process_document(
    file_path: str,
    document_id: int,
    filename: str
):
    # 1. Extract PDF text
    pages, page_count = extract_text_from_pdf(
        file_path
    )

    # 2. Create chunks
    chunks = create_chunks(
        pages
    )

    # 3. Extract chunk text
    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    # 4. Generate embeddings
    embeddings = generate_embeddings(
        texts
    )

    # 5. Create metadata for every chunk
    metadata = []

    for index, chunk in enumerate(chunks):

        metadata.append({
            "document_id": document_id,
            "filename": filename,
            "page_number": chunk["page_number"],
            "chunk_index": index
        })

    # 6. Add embeddings to existing FAISS store
    add_to_vector_store(
        embeddings,
        metadata
    )

    # 7. Return processing information
    return {
        "pages": pages,
        "page_count": page_count,
        "chunks": chunks,
        "chunk_count": len(chunks),
        "embeddings": embeddings,
        "metadata": metadata
    }