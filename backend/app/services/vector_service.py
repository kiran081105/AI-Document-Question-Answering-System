import os
import json

import faiss
import numpy as np


VECTOR_STORE_DIR = "vector_store"

INDEX_PATH = os.path.join(
    VECTOR_STORE_DIR,
    "index.faiss"
)

METADATA_PATH = os.path.join(
    VECTOR_STORE_DIR,
    "metadata.json"
)


# =========================================
# CREATE VECTOR STORE
# =========================================

def create_vector_store(embeddings, metadata):

    os.makedirs(
        VECTOR_STORE_DIR,
        exist_ok=True
    )

    vectors = np.asarray(
        embeddings,
        dtype="float32"
    )

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(vectors)

    faiss.write_index(
        index,
        INDEX_PATH
    )

    with open(
        METADATA_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            metadata,
            file,
            indent=4,
            ensure_ascii=False
        )

    return index


# =========================================
# LOAD VECTOR STORE
# =========================================

def load_vector_store():

    if not os.path.exists(INDEX_PATH):

        return None, []


    index = faiss.read_index(
        INDEX_PATH
    )


    if os.path.exists(METADATA_PATH):

        with open(
            METADATA_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            metadata = json.load(file)

    else:

        metadata = []


    return index, metadata


# =========================================
# ADD TO EXISTING VECTOR STORE
# =========================================

def add_to_vector_store(
    embeddings,
    metadata
):

    os.makedirs(
        VECTOR_STORE_DIR,
        exist_ok=True
    )


    vectors = np.asarray(
        embeddings,
        dtype="float32"
    )


    # -------------------------------------
    # LOAD EXISTING STORE
    # -------------------------------------

    index, existing_metadata = (
        load_vector_store()
    )


    # -------------------------------------
    # IF NO VECTOR STORE EXISTS
    # -------------------------------------

    if index is None:

        return create_vector_store(
            embeddings,
            metadata
        )


    # -------------------------------------
    # CHECK DIMENSION
    # -------------------------------------

    if vectors.shape[1] != index.d:

        raise ValueError(
            "Embedding dimension does not "
            "match the existing FAISS index."
        )


    # -------------------------------------
    # ADD NEW VECTORS
    # -------------------------------------

    index.add(
        vectors
    )


    # -------------------------------------
    # ADD METADATA
    # -------------------------------------

    existing_metadata.extend(
        metadata
    )


    # -------------------------------------
    # SAVE FAISS INDEX
    # -------------------------------------

    faiss.write_index(
        index,
        INDEX_PATH
    )


    # -------------------------------------
    # SAVE METADATA
    # -------------------------------------

    with open(
        METADATA_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            existing_metadata,
            file,
            indent=4,
            ensure_ascii=False
        )


    return {
        "vectors_added": len(embeddings),
        "total_vectors": index.ntotal
    }


# =========================================
# SEARCH VECTOR STORE
# =========================================

def search_vector_store(
    query_embedding,
    index,
    metadata,
    top_k=5,
    document_id=None
):

    query_vector = np.asarray(
        [query_embedding],
        dtype="float32"
    )


    # =====================================
    # ALL DOCUMENTS
    # =====================================

    if document_id is None:

        distances, indices = index.search(
            query_vector,
            top_k
        )

        results = []


        for distance, index_position in zip(
            distances[0],
            indices[0]
        ):

            if index_position == -1:
                continue


            document = metadata[
                int(index_position)
            ]


            results.append({
                "document": document,
                "distance": float(distance)
            })


        return results


    # =====================================
    # FIND SELECTED DOCUMENT CHUNKS
    # =====================================

    selected_indices = []


    for position, document in enumerate(
        metadata
    ):

        if int(
            document["document_id"]
        ) == int(document_id):

            selected_indices.append(
                position
            )


    # =====================================
    # DOCUMENT NOT FOUND
    # =====================================

    if not selected_indices:

        return []


    # =====================================
    # GET ALL FAISS VECTORS
    # =====================================

    all_vectors = index.reconstruct_n(
        0,
        index.ntotal
    )


    # Select only vectors belonging
    # to the requested document

    selected_vectors = all_vectors[
        selected_indices
    ]


    # =====================================
    # CALCULATE L2 DISTANCE
    # =====================================

    query = query_vector[0]


    distances = np.linalg.norm(
        selected_vectors - query,
        axis=1
    )


    # =====================================
    # TOP K
    # =====================================

    top_positions = np.argsort(
        distances
    )[:top_k]


    results = []


    for position in top_positions:

        metadata_position = (
            selected_indices[
                int(position)
            ]
        )


        document = metadata[
            metadata_position
        ]


        results.append({
            "document": document,
            "distance": float(
                distances[
                    int(position)
                ]
            )
        })


    return results

def delete_document_from_vector_store(document_id):

    index, metadata = load_vector_store()

    if index is None:
        return {
            "deleted_vectors": 0,
            "total_vectors": 0
        }

    # Find metadata entries that belong
    # to the document we want to delete

    keep_indices = []

    deleted_count = 0

    for position, document in enumerate(metadata):

        if int(document["document_id"]) == int(document_id):

            deleted_count += 1

        else:

            keep_indices.append(position)

    # Document not found

    if deleted_count == 0:

        return {
            "deleted_vectors": 0,
            "total_vectors": index.ntotal
        }

    # Get all existing vectors

    all_vectors = index.reconstruct_n(
        0,
        index.ntotal
    )

    # Keep only vectors that don't
    # belong to the deleted document

    remaining_vectors = all_vectors[
        keep_indices
    ]

    # Create a new FAISS index

    if len(remaining_vectors) > 0:

        dimension = remaining_vectors.shape[1]

        new_index = faiss.IndexFlatL2(
            dimension
        )

        new_index.add(
            remaining_vectors.astype(
                "float32"
            )
        )

    else:

        new_index = None

    # Save new index

    if new_index is None:

        if os.path.exists(INDEX_PATH):
            os.remove(INDEX_PATH)

    else:

        faiss.write_index(
            new_index,
            INDEX_PATH
        )

    # Keep corresponding metadata

    new_metadata = [
        metadata[position]
        for position in keep_indices
    ]

    # Save metadata

    with open(
        METADATA_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            new_metadata,
            file,
            indent=4,
            ensure_ascii=False
        )

    return {
        "deleted_vectors": deleted_count,
        "total_vectors": (
            0
            if new_index is None
            else new_index.ntotal
        )
    }