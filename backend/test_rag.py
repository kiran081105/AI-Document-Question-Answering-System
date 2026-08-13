from app.services.embedding_service import generate_embeddings
from app.services.vector_store import FAISSVectorStore
from app.services.rag_service import answer_question


documents = [
    {
        "text": """
        Machine learning is a subset of artificial intelligence.
        It allows computers to learn patterns from data.
        """,
        "page_number": 1
    },
    {
        "text": """
        Supervised learning uses labeled training data.
        The model learns a relationship between inputs and outputs.
        """,
        "page_number": 2
    },
    {
        "text": """
        Python is a popular programming language used
        in data science and machine learning.
        """,
        "page_number": 3
    }
]


texts = [
    document["text"]
    for document in documents
]


embeddings = generate_embeddings(texts)


vector_store = FAISSVectorStore(
    dimension=len(embeddings[0])
)


vector_store.add(
    embeddings,
    documents
)


question = "What is supervised learning?"


result = answer_question(
    question,
    vector_store,
    top_k=2
)


print("\nANSWER:")
print(result["answer"])


print("\nSOURCES:")

for source in result["sources"]:

    print(
        "Page:",
        source["document"]["page_number"]
    )

    print(
        "Score:",
        source["score"]
    )