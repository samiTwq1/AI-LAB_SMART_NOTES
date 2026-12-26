from django.conf import settings
from openai import OpenAI


def ask_ai(prompt):
    if settings.AI_PRACTICE_MODE:
        return "Practice mode: the AI answer will appear here."

    client = OpenAI()
    response = client.responses.create(
        model=settings.AI_MODEL,
        instructions="You are a helpful study assistant. Use simple words.",
        input=prompt,
    )
    return response.output_text
