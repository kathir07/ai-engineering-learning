# Hello World: First LLM Call

A small Python project with a basic hello-world script and an interactive chat
example that sends a prompt to a language model through the Groq API.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)
- A Groq API key for the LLM example

## Setup

From the repository root, install the shared project dependencies:

```shell
uv sync
```

Create `day-01/.env` and add your Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep the `.env` file private; do not commit API keys.

## Run

Run the basic hello-world script:

```shell
uv run python day-01/hello_world/main.py
```

Run the interactive LLM example:

```shell
uv run python day-01/hello_world/hello_llm.py
```

Enter a prompt when asked. The example uses the `openai/gpt-oss-20b` model
through Groq.

## Project files

- `main.py` — prints a basic hello-world message.
- `hello_llm.py` — loads the API key from `.env`, prompts for input, and prints
  the model's response.
- Root `pyproject.toml` and `uv.lock` — declare and lock dependencies shared
  by all daily exercises.