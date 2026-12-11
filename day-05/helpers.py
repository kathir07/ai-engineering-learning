import os, csv
from dotenv import load_dotenv
from groq import Groq
from faker import Faker

load_dotenv()
departments = [
            "Technical",
            "Sales",
            "Human Resources",
            "Finance",
            "IT"
        ]

def generate_employees(count: int) -> list[dict] | bool:
    """ Generate Fake employees based on the give count"""

    try:
        fake = Faker()
        max_id = max(1000, count * 10)
        employees = []
        used_hire_dates = set()

        for _ in range(count):
            hire_date = fake.date_between(start_date="-26y", end_date="today").isoformat()
            while hire_date in used_hire_dates:
                hire_date = fake.date_between(start_date="-26y", end_date="today").isoformat()
            used_hire_dates.add(hire_date)

            employees.append({
                "id": fake.unique.random_int(min=1, max=max_id),
                "name": fake.name(),
                "department": fake.random_element(elements=departments),
                "salary": fake.random_int(min=20000, max=200000),
                "hire_date": hire_date
            })

        return employees
    except Exception as err:
        print(err)
        return False

def load_employees_csv(employees: list[dict], file_name: str) -> bool:
    """ Convert the generated fake employees into csv file"""
    try:
        with open (file_name, "w", newline="") as csvfile:
            field_names = ["id", "name", "department", "salary", "hire_date"]

            writer = csv.DictWriter(csvfile, fieldnames=field_names)

            writer.writeheader()

            writer.writerows(employees)

        return True

    except Exception as err:
        print(err)
        return False

def filter_by_departmet(file_name: str, department: str, desc_order: bool = True) -> list[dict] | None:
    """Filter the employees by department and Sorting by Name"""
    try:
        if department not in departments:
            raise ValueError("Department Name Not Available!")

        with open(file_name, "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            filter_rows = []

            for row in reader:
                if row['department'] == department:
                    row['salary'] = float(row['salary'])
                    filter_rows.append(row)

        filter_rows = sorted(filter_rows, key=lambda d: d["name"], reverse=desc_order)

        if len(filter_rows) <= 0:
            print("Details Not Found!")
            return None
        
        return filter_rows
           
        
    except Exception as err:
        print(err)
        return None

def llm_summary(file_name: str) ->str | None:
    """Get the summary using llm based on the department headcount"""
    try:
        dept_headcount = {}
        with open(file_name, "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                dep_name = row['department']
                dept_headcount[dep_name] = dept_headcount.get(dep_name, 0) + 1

        client =  Groq(api_key=os.getenv('GROQ_API_KEY'))

        user_query = (f"Assume you are the Analyst, Based on the given head count by department details, give your insights and summary.  {dept_headcount}")

        chat_completion = client.chat.completions.create(
            messages= [{
                "role": "system", "content": "you are helpful assistant"},
                {"role": "user", "content": user_query
            }],
            model="openai/gpt-oss-20b",
            temperature=0.5,

        )

        return chat_completion.choices[0].message.content

    except Exception as err:
        print(err)
        return None


