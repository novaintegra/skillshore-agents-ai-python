import json

import anthropic
from dotenv import load_dotenv

load_dotenv()  # reads ANTHROPIC_API_KEY from the .env file
client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
MAX_STEPS = 5

PRICES = {"coffee": 4500, "lunch": 18000, "dessert": 7000}


def get_price(product: str) -> dict:
    """Look up a product's price in the list."""
    if product in PRICES:
        return {"product": product, "price_cop": PRICES[product]}
    return {"error": f"Product does not exist: {product}"}


tools = [
    {
        "name": "get_price",
        "description": "Returns the price in Colombian pesos of a menu product. Products: coffee, lunch, dessert.",
        "input_schema": {
            "type": "object",
            "properties": {"product": {"type": "string", "description": "Product name, lowercase"}},
            "required": ["product"],
        },
    }
]

messages = [{"role": "user", "content": "How much do I pay for two lunches and a coffee?"}]

for step in range(1, MAX_STEPS + 1):
    response = client.messages.create(model=MODEL, max_tokens=1024, tools=tools, messages=messages)
    print(f"Step {step}: stop_reason = {response.stop_reason}")

    if response.stop_reason != "tool_use":
        break

    messages.append({"role": "assistant", "content": response.content})
    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"  The model asks for: {block.name}({block.input})")
            result = get_price(**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(result)})
    messages.append({"role": "user", "content": results})

for block in response.content:
    if block.type == "text":
        print(block.text)
