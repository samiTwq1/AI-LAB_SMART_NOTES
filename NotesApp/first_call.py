from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from the .env file.
load_dotenv()

# The client finds the key by itself, so it never appears in the code.
client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    instructions="You are a friendly Python teacher. Use simple words.",
    input="What is a dictionary? Answer in 2 sentences.",
)

print(response.output_text)

print()
print("Input tokens:", response.usage.input_tokens)
print("Output tokens:", response.usage.output_tokens)
