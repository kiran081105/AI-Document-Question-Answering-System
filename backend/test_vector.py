from app.services.embedding_service import generate_embeddings
from app.services.vector_store import FAISSVectorStore


documents = [
    {
        "text": "Machine learning is a subset of artificial intelligence.",
        "page_number": 1
    },
    {
        "text": "Supervised learning uses labeled training data.",
        "page_number": 2
    },
    {
        "text": "Python is a popular programming language.",
        "page_number": 3
    },
    {
        "text": "Neural networks are inspired by the human brain.",
        "page_number": 4
    }
]


texts = [document["text"] for document in documents]

embeddings = generate_embeddings(texts)

vector_store = FAISSVectorStore(
    dimension=len(embeddings[0])
)

vector_store.add(
    embeddings,
    documents
)


query = "What is machine learning?"

query_embedding = generate_embeddings([query])[0]

results = vector_store.search(
    query_embedding,
    top_k=2
)


for result in results:

    print("\n--------------------")

    print("Score:", result["score"])

    print(
        "Page:",
        result["document"]["page_number"]
    )

    print(
        "Text:",
        result["document"]["text"]
    )