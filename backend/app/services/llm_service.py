from groq import Groq

from app.core.config import settings


client = Groq(
    api_key=settings.groq_api_key
)


def generate_answer(question: str, context: str):

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the provided context.

If the answer cannot be found in the context,
say:

"I couldn't find this information in the document."

Do not invent information.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model=settings.groq_model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content