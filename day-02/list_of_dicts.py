def info_details(users):

    for user in users:
        print(f"{user['name']} ({user["age"]}) knows: {", ".join(user['skills'])}")


if __name__ == "__main__":
    users = [
    {"name": "Asha", "age": 25, "skills": ["php", "sql"]},
    {"name": "Karan", "age": 31, "skills": ["python", "ml"]},
    {"name": "Meera", "age": 28, "skills": ["php", "python"]},
    ]

    info_details(users)

