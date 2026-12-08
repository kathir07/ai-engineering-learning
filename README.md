# AI Engineering Learning

Daily Python and AI engineering exercises. Each day's work lives in its own
folder, while the repository uses one shared Python environment and dependency
lockfile.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

Install uv once, then from the repository root create or sync the shared
environment:

```shell
uv sync
```

Run an exercise from the repository root with `uv run`. For example:

```shell
uv run python day-01/hello_world/main.py
uv run python day-01/hello_world/hello_llm.py
```

For the Day 1 LLM example, copy `day-01/.env.example` to `day-01/.env` and add
your Groq API key. Keep `.env` files private; they are ignored by Git.

## Daily exercises

### Day 1: Python basics and Groq LLM

- `day-01/hello_world/main.py` - prints a hello-world message.
- `day-01/hello_world/hello_llm.py` - sends prompts to a Groq-hosted language
  model.

### Day 2: Python lists and dictionaries

- `day-02/shopping_list.py` - demonstrates common list operations.
- `day-02/grades_list.py` - uses index lookup, statistics, and filtering for
  a list of scores.
- `day-02/students_profile_dict.py` - demonstrates dictionary create, read,
  update, delete, and iteration operations.
- `day-02/word_counter_dict.py` - splits text and counts word frequencies.
- `day-02/list_of_dicts.py` - prints structured data from a list of user
  dictionaries.

Run all Day 2 exercises from the repository root:

```shell
uv run python day-02/shopping_list.py
uv run python day-02/grades_list.py
uv run python day-02/students_profile_dict.py
uv run python day-02/word_counter_dict.py
uv run python day-02/list_of_dicts.py
```

## Adding daily exercises

Create a folder for the new day (for example, `day-02/`) and put that day's
scripts or task folders inside it. Use the same `uv run` command pattern; you
do not need a separate environment for each day.

If an exercise needs a new dependency, add it from the repository root:

```shell
uv add package-name
```

This updates the shared `pyproject.toml` and `uv.lock`. Commit both files along
with the exercise so the environment can be reproduced.