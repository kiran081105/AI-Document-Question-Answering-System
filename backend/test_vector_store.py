from app.services.vector_service import (
    create_vector_store,
    load_vector_store,
    search_vector_store
)


embeddings = [
    [0.1, 0.2, 0.3],
    [0.2, 0.1, 0.4],
    [0.9, 0.8, 0.7]
]


metadata = [
    {
        "document_id": 1,
        "filename": "test.pdf",
        "page_number": 1,
        "chunk_index": 0
    },
    {
        "document_id": 1,
        "filename": "test.pdf",
        "page_number": 1,
        "chunk_index": 1
    },
    {
        "document_id": 1,
        "filename": "test.pdf",
        "page_number": 2,
        "chunk_index": 2
    }
]


create_vector_store(
    embeddings,
    metadata
)


index, loaded_metadata = load_vector_store()


print("FAISS vectors:", index.ntotal)

print("Metadata:", loaded_metadata)


query = [0.1, 0.2, 0.3]

distances, indices = search_vector_store(
    index,
    query,
    top_k=2
)


print("Distances:", distances)

print("Indices:", indices)