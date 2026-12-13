# Video 1: your first AI agent in Python

One model, one tool and one loop, in about 50 lines and with no frameworks.

## What it does

You ask how much you pay for two lunches and a coffee. The model does not know the prices: it asks to run the `get_price` function, receives the result and answers.

## How to run it

From the repository root, with the environment active and your key in `.env`:

```bash
python 01-first-agent/agent.py
```

Expected output (the steps may vary a little):

```text
Step 1: stop_reason = tool_use
  The model asks for: get_price({'product': 'lunch'})
  The model asks for: get_price({'product': 'coffee'})
Step 2: stop_reason = end_turn
Two lunches and a coffee come to 40,500 pesos.
```

## Practice

1. Change the question to a product that does not exist (for example, a pizza) and watch how the model reacts to the error.
2. Change `MAX_STEPS` to 1 and see what happens.
3. Add a new product to `PRICES` and to the tool description.
