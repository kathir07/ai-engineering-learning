import httpx

def api_timeout_error() -> None:
    '''Timeout error example '''
    try:
        httpx.get("https://httpbin.org/delay/5", timeout=1.0)

    except httpx.TimeoutException as err:
        print(err)

def api_call_param(**params) -> None:
    ''' call the api using paramer and handle the exception'''
    try:
        r = httpx.get(f"https://jsonplaceholder.typicode.com/posts", params=params, timeout=1.0)
        r.raise_for_status()      
        print(r.json())
    except httpx.HTTPStatusError as err:
        print(f"Server returned {err.response.status_code}")
        print(err)
    except httpx.RequestError as err:
        print(err)
        
        
def basic_api_call() -> None:
    ''' basic api call using httpx and show the details neatly'''
    r = httpx.get("https://jsonplaceholder.typicode.com/users")

    print(f"Status Code: {r.status_code}")

    for data in r.json():
        print(f"ID: {data['id']}")
        print(f"Name: {data['name']}")
        print(f"Username: {data['username']}")
        print(f"Email: {data['email']}")
        print('\n***********************')

def main() -> None:
    # basic_api_call()
    api_call_param(userId=1, id=1)
    # api_timeout_error()

if __name__ == "__main__":
    main()
  



