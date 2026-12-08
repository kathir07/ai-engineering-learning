
if __name__ == "__main__":
    student = {"name": "Ravi", "age": 22, "city": "Pune"}
    print(f"Student Name is: {student['name']}")
    
    student["Course"] = "AI"
    print(f"\nCourse Added: {student}")

    student["age"] = 23
    print(f"\nAge Updated: {student}")

    print(f"\n Safety Read: {student.get("email", "email not provided")}")

    print(f"\nCity Deleted: {student.pop("city")}")

    print(f"\n*** Student Info ***")
    for key, val in student.items():
        print(f"{key}: {val}")

    