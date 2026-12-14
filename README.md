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

Run an exercise from the repository root with `uv run`:

```shell
uv run python day-01/hello_world/main.py
uv run python day-01/hello_world/hello_llm.py
uv run python day-03/main.py
uv run python day-04/main.py
uv run python day-05/main.py
uv run python day-06/main.py
uv run python day-07/basic_api/src/basic_api/__init__.py
```

For the Day 1 LLM example, copy `day-01/.env.example` to `day-01/.env` and add
your Groq API key. Keep `.env` files private; they are ignored by Git.

The Day 5 LLM summary also requires `GROQ_API_KEY`. Add it to a root `.env`
file:

```dotenv
GROQ_API_KEY=your-api-key
```

When running Day 5 from the repository root, this command creates
`employees.csv`, filters the Finance department, and prints an LLM-generated
headcount summary:

```shell
uv run python day-05/main.py
```

The Day 6 leave-count exercise reads JSON request files from
`day-06/leave_requests/`, validates each file independently, and writes valid
requests with their weekday leave count to `day-06/output/leave_calc.json`.
Unreadable JSON and missing required keys are reported separately:

```shell
uv run python day-06/main.py
```

## Daily exercise index

| Day | Topic | Entry point |
| --- | --- | --- |
| [Day 1](day-01/) | Python basics and Groq LLM | `day-01/hello_world/main.py` |
| [Day 2](day-02/) | Python lists and dictionaries | `day-02/` |
| [Day 3](day-03/) | Python modules, imports, functions, and types | `day-03/main.py` |
| [Day 4](day-04/) | Bank account class and custom exceptions | `day-04/main.py` |
| [Day 5](day-05/) | Fake employee CSV generation and Groq summary | `day-05/main.py` |
| [Day 6](day-06/) | JSON leave-request validation and weekday calculation | `day-06/main.py` |
| [Day 7](day-07/basic_api/) | Basic HTTP API calls and exception handling | `day-07/basic_api/src/basic_api/__init__.py` |

Replace `day-NN` with the desired exercise folder and run its Python file:

```shell
uv run python day-NN/path/to/script.py
```

## Adding daily exercises

Create a new folder for each day, for example `day-04/`, and place that day's
scripts or task folders inside it. Use the shared `uv run` command pattern; you
do not need a separate environment for each day.

After adding a day, add one row to the **Daily exercise index** table. If the
day includes setup or run instructions that do not fit in the table, add a
short `README.md` inside that day's folder.

If an exercise needs a new dependency, add it from the repository root:

```shell
uv add package-name
```

This updates the shared `pyproject.toml` and `uv.lock`. Commit both files along
with the exercise so the environment can be reproduced.