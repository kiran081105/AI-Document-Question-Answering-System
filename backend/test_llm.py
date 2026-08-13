from app.services.llm_service import generate_answer


context = """
Machine learning is a subset of artificial intelligence.
It allows computers to learn patterns from data.

Supervised learning uses labeled training data
to learn a relationship between input and output.
"""


question = "What is supervised learning?"


answer = generate_answer(
    question,
    context
)


print("\nAnswer:")
print(answer)