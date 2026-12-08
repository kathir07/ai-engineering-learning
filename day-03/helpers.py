def greet(name: str, greeting: str = "Hello") -> str:
    print(f"{greeting} {name}!") 

def calculate_total(*prices: float, tax_rate: float = 0.18) -> float:
    """ Sum the prices and return the tax rate of the sum of prices"""
    return round(sum(prices) * tax_rate,2) if prices else 0 

def build_profile(name: str, age: int, **extras: str) -> dict[str, str | int]:
    """ convert and return the user information in dictionary"""
    info_dict = {}
    info_dict['name'] = name
    info_dict['age'] = age
    info_dict.update(extras)
    return info_dict

def find_user(users: list[dict[str, str | int]], name:str, default: str | None = None) -> dict[str, str | int] | None:
    """ return user profile based on the first name match"""
    user =  next((u for u in users if u['name'] == name), default)
    return user
    


