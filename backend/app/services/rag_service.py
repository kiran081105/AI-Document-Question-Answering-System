from app.services.embedding_service import generate_embeddings
from app.services.llm_service import generate_answer


# Minimum similarity requirement.
# FAISS uses L2 distance, so LOWER is better.

RELEVANCE_THRESHOLD = 1.30


def build_context(results):

    context_parts = []

    for result in results:

        document = result["document"]

        context_parts.append(
            f"""
Source: {document['filename']}
Page: {document['page_number']}

{document['text']}
"""
        )

    return "\n".join(context_parts)


def filter_relevant_results(
    results,
    threshold=RELEVANCE_THRESHOLD
):

    relevant_results = []

    for result in results:

        distance = result["distance"]

        if distance <= threshold:

            relevant_results.append(
                result
            )

    return relevant_results


def answer_question(
    question,
    vector_store,
    top_k=8,
    document_id=None,
    chat_history=None
):
    if chat_history is None:
       chat_history = []

    # ---------------------------------
    # Generate question embedding
    # ---------------------------------

    query_embedding = generate_embeddings(
        [question]
    )[0]


    # ---------------------------------
    # Retrieve candidate chunks
    # ---------------------------------

    results = vector_store.search(
        query_embedding,
        top_k=top_k,
        document_id=document_id
    )


    # ---------------------------------
    # Filter irrelevant chunks
    # ---------------------------------

    relevant_results = filter_relevant_results(
        results
    )


    # ---------------------------------
    # No relevant information
    # ---------------------------------

    if not relevant_results:

        return {
            "answer": (
                "I could not find relevant "
                "information in the selected "
                "document."
            ),
            "sources": []
        }


    # ---------------------------------
    # Build context
    # ---------------------------------

    context = build_context(
        relevant_results
    )


    # ---------------------------------
    # Generate grounded answer
    # ---------------------------------

    chat_history_text = build_chat_history(
    chat_history
)

    answer = generate_answer(
    question,
    context,
    chat_history_text
)


    return {
    "answer": answer,
    "sources": format_sources(
        relevant_results
    )
}

def format_sources(results):

    sources = []

    for result in results:

        document = result["document"]

        sources.append({
            "document_id": document["document_id"],
            "filename": document["filename"],
            "page_number": document["page_number"],
            "chunk_index": document["chunk_index"],
            "distance": round(
                result["distance"],
                4
            )
        })

    return sources

def build_chat_history(chat_history):

    if not chat_history:
        return ""

    history_parts = []

    for message in chat_history[-6:]:

        role = message.get("role", "")
        content = message.get("content", "")

        if role and content:

            history_parts.append(
                f"{role}: {content}"
            )

    return "\n".join(history_parts)