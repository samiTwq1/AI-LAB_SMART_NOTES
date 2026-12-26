import time

from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from the .env file.
load_dotenv()

client = OpenAI()

QUESTION = "Explain what a Django model is, in 2 short sentences."

# Prices are in US dollars per million tokens.
MODELS = [
    {"name": "gpt-6.2-sol", "input_price": 2.00, "output_price": 10.00},
    {"name": "gpt-6-luna", "input_price": 0.10, "output_price": 0.50},
]

for model in MODELS:
    start = time.perf_counter()
    response = client.responses.create(model=model["name"], input=QUESTION)
    seconds = time.perf_counter() - start

    input_cost = response.usage.input_tokens * model["input_price"] / 1_000_000
    output_cost = response.usage.output_tokens * model["output_price"] / 1_000_000
    cost = input_cost + output_cost

    print("=====", model["name"], "=====")
    print(response.output_text)
    print()
    print(f"Time: {seconds:.2f} seconds")
    print(f"Cost of 1 call: ${cost:.6f}")
    print(f"Cost of 1000 calls: ${cost * 1000:.4f}")
    print()
