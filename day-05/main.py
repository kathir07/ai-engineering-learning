import helpers
if __name__ == "__main__":
    file_name = "employees.csv"

    employees = helpers.generate_employees(50)
    if not employees:
        print("No Employees Generated!")
        exit()

    emp_file = helpers.load_employees_csv(employees, file_name)

    if not emp_file:
        print("Employee file not created!")
    
    print(f"Filtered Employee List: \n {helpers.filter_by_departmet(file_name, 'Finance')}")

    print(f"{helpers.llm_summary(file_name)}")
