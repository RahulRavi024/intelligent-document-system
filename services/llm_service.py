from openai import OpenAI
from config import GROQ_API_KEY, GROQ_MODEL


def generate_answer(question, context):

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer the question using only the provided context. "
                    "If the answer is not available in the context, "
                    "say that you don't know."
                )
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {question}
                """
            }
        ]
    )

    return response.choices[0].message.content