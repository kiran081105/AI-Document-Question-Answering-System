import numpy as np

from app.services.embedding_service import generate_embeddings


texts = [
    "What is machine learning?",
    "Explain machine learning.",
    "What is the capital of France?"
]

embeddings = generate_embeddings(texts)


similarity_1_2 = np.dot(embeddings[0], embeddings[1])
similarity_1_3 = np.dot(embeddings[0], embeddings[2])

print("Similarity between text 1 and 2:", similarity_1_2)
print("Similarity between text 1 and 3:", similarity_1_3)