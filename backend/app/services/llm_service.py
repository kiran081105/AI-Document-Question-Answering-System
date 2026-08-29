from dotenv import load_dotenv
from groq import Groq

from app.core.config import settings

load_dotenv()

client = Groq(
    api_key=settings.groq_api_key
)


def generate_answer(
    question,
    context,
    chat_history=""
):

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the
provided document context.

Rules:

1. Use only information supported by the document.
2. Do not use outside knowledge.
3. Do not invent information.
4. Use conversation history to understand
   follow-up questions and references such as
   "it", "they", "this", or "that".
5. If the answer is not available in the document,
   say:
   "I could not find this information in the selected document."
6. Keep the answer clear and concise.

    CONVERSATION HISTORY:
    ---------------------
    {chat_history}
    ---------------------

    DOCUMENT CONTEXT:
    -----------------
    {context}
    -----------------

    CURRENT QUESTION:
    {question}

    ANSWER:
    """

    # Keep your existing Groq API call below this point.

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