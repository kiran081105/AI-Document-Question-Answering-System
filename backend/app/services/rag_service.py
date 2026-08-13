from app.services.embedding_service import generate_embeddings
from app.services.llm_service import generate_answer


def build_context(results):

    context_parts = []

    for result in results:

        document = result["document"]

        context_parts.append(
            f"""
Source: Page {document['page_number']}

{document['text']}
"""
        )

    return "\n".join(context_parts)


def answer_question(
    question,
    vector_store,
    top_k=5
):

    query_embedding = generate_embeddings(
        [question]
    )[0]

    results = vector_store.search(
        query_embedding,
        top_k=top_k
    )

    context = build_context(results)

    answer = generate_answer(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": results
    }