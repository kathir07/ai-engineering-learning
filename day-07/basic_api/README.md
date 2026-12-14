# Day 7: Basic API Calls

This exercise uses `httpx` to call JSONPlaceholder and handle API errors.

## Features

- Call the users endpoint and print selected user details.
- Call the posts endpoint with query parameters.
- Handle HTTP status errors with `HTTPStatusError`.
- Handle network, timeout, and connection errors with `RequestError`.
- Demonstrate timeout handling separately.

## Run

From the repository root:

```shell
uv run --project day-07/basic_api basic-api
```

You can also run the module directly:

```shell
uv run --project day-07/basic_api python -m basic_api
```

## Example

```python
def api_call_param(**params) -> None:
    try:
        response = httpx.get(
            "https://jsonplaceholder.typicode.com/posts",
            params=params,
            timeout=1.0,
        )
        response.raise_for_status()
        print(response.json())
    except httpx.HTTPStatusError as err:
        print(f"Server returned {err.response.status_code}")
        print(err)
    except httpx.RequestError as err:
        print(err)
```

`response.raise_for_status()` raises `HTTPStatusError` for 4xx or 5xx responses.
It does not raise an exception for successful 2xx responses.

`RequestError` covers request failures such as connection errors and timeouts.
Use `TimeoutException` separately when timeout-specific handling is needed.