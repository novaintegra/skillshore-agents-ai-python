# AI Agents with Python, from scratch

> 🎬 You can find the videos of the course at [Skillshore.co](https://skillshore.co/en/courses).

Exercises for the **AI Agents with Python** video series from [Skillshore](https://skillshore.co), by NOVAINTEGRA. (Spanish version: [skillshore-agentes-ia-python](https://github.com/novaintegra/skillshore-agentes-ia-python).)

Step by step, with Python in VS Code, you build a coffee shop's order assistant. Each video adds one capability to the same project, and every folder in this repository can be run on its own.

| # | Folder | What you build | Video |
| --- | --- | --- | --- |
| 1 | [`01-first-agent`](01-first-agent) | An agent with one tool and the loop that ties them together | Coming soon |
| 2 | `02-several-tools` | Several tools and how the model decides which to use | Coming soon |
| 3 | `03-data-and-context` | Your own data with SQLite and context handling | Coming soon |
| 4 | `04-mcp` | Your own MCP server | Coming soon |
| 5 | `05-evaluations` | Test cases to measure the agent | Coming soon |
| 6 | `06-production` | Limits, permissions, costs and logging | Coming soon |

## Requirements

- Python 3.10 or later and VS Code.
- A Claude API key, created in the Anthropic console. Each person uses their own.

## Getting started

```bash
git clone https://github.com/novaintegra/skillshore-agents-ai-python.git
cd skillshore-agents-ai-python
python -m venv .venv
.venv\Scripts\activate          # Mac and Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # Mac and Linux: cp .env.example .env
```

Open `.env` and replace `your_key_here` with your key. The `.env` file is not pushed to GitHub: it is in `.gitignore`. Never paste your key into the code.

Then enter a video's folder and run its file:

```bash
python 01-first-agent/agent.py
```

## Costs

The exercises use `claude-haiku-5-5`, the most economical model in the family. Each run uses a very small number of tokens; check current prices in Claude's official documentation.

## Notice

This is practice code for learning, not production code. The data is made up. Review permissions, limits and security before taking anything similar to a company (video 6 is about exactly that).

## License

[MIT](LICENSE). The videos and channel material remain the property of their authors.
