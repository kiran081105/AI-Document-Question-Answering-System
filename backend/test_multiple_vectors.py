from app.services.vector_service import (
    add_to_vector_store,
    load_vector_store
)


# -------------------------
# Document 1
# -------------------------

embeddings_1 = [
    [0.1, 0.2, 0.3],
    [0.2, 0.1, 0.4],
    [0.9, 0.8, 0.7]
]

metadata_1 = [
    {
        "document_id": 1,
        "filename": "document1.pdf",
        "page_number": 1,
        "chunk_index": 0
    },
    {
        "document_id": 1,
        "filename": "document1.pdf",
        "page_number": 1,
        "chunk_index": 1
    },
    {
        "document_id": 1,
        "filename": "document1.pdf",
        "page_number": 2,
        "chunk_index": 2
    }
]


add_to_vector_store(
    embeddings_1,
    metadata_1
)


index, metadata = load_vector_store()

print("After document 1:")
print("FAISS vectors:", index.ntotal)
print("Metadata:", len(metadata))


# -------------------------
# Document 2
# -------------------------

embeddings_2 = [
    [0.3, 0.3, 0.2],
    [0.4, 0.1, 0.5],
    [0.8, 0.9, 0.6]
]

metadata_2 = [
    {
        "document_id": 2,
        "filename": "document2.pdf",
        "page_number": 1,
        "chunk_index": 0
    },
    {
        "document_id": 2,
        "filename": "document2.pdf",
        "page_number": 2,
        "chunk_index": 1
    },
    {
        "document_id": 2,
        "filename": "document2.pdf",
        "page_number": 2,
        "chunk_index": 2
    }
]


add_to_vector_store(
    embeddings_2,
    metadata_2
)


index, metadata = load_vector_store()

print("\nAfter document 2:")
print("FAISS vectors:", index.ntotal)
print("Metadata:", len(metadata))
