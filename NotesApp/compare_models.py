import time

from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY from the .env file.
load_dotenv()

client = OpenAI()

QUESTION = "What is the difference between a list and a tuple in Python?"

# Prices are in US dollars per million tokens.
MODELS = [
    {"name": "gpt-6.3-astra", "input_price": 8.00, "output_price": 40.00},
    {"name": "gpt-6-luna", "input_price": 0.10, "output_price": 0.50},
]

for model in MODELS:
    start = time.perf_counter()
    response = client.responses.create(
        model=model["name"],
        max_output_tokens=2000,
        reasoning={"effort": "low"},
        input=QUESTION,
    )
    seconds = time.perf_counter() - start

    input_cost = response.usage.input_tokens * model["input_price"] / 1_000_000
    output_cost = response.usage.output_tokens * model["output_price"] / 1_000_000

    print("=====", model["name"], "=====")
    print(response.output_text)
    print()
    print(f"Time: {seconds:.2f} seconds")
    print(f"Cost: ${input_cost + output_cost:.6f}")
    print()
