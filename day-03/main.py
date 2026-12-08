import helpers
from helpers import build_profile
import helpers as h



users = [
    {"name": "Asha", "age": 25, "skills": ["php", "sql"]},
    {"name": "Karan", "age": 31, "skills": ["python", "ml"]},
    {"name": "Meera", "age": 28, "skills": ["php", "python"]},
]

if __name__ == "__main__":
    helpers.greet(greeting="Hi", name="Kathir")

    total = helpers.calculate_total(10,10,10, tax_rate=0.18)
    print(f"Total is: {total}")

    profile =build_profile(name="Kathir", age=31, city="CBE", role="Software Developer")
    print(f"Profile detail is: {profile}")

    user_info = h.find_user(users=users, name="Karan", default="Not Found!")
    print(f"User Information: {user_info}")
    