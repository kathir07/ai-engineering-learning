import json
from pathlib import Path
from datetime import date, timedelta



def read_file(folder_path: str, file_name: str) -> dict | None:

    """ Read the json file data using folder path and file name"""

    try:
        file = Path(f"{folder_path}/{file_name}")

        with open(file, "r", encoding="utf-8") as f:
            data =  json.load(f)

        return data
       
    except FileNotFoundError as err:
        print(err)
        return None

    except Exception as err:
        print(err)
        return None
        

def leave_days_calc(start_date: date, end_date: date, inclusive = True) -> int | None:

    """ calculate the count of leave days using start and end date"""
    try:
        if (end_date < start_date):
            raise ValueError("End Date Should not be less than Start Date!")
        
        leave_days = end_date - start_date

        leave_count = leave_days.days + 1 if inclusive else leave_days.days

        leavedays_count = 0

        for i in range(leave_count):
            day = start_date + timedelta(days=i)
            if day.weekday() < 5:
                leavedays_count += 1
        return leavedays_count
    
    except Exception as err:
        print(err)
        return None

def update_leave_count(folder_path: str) -> None:
    """ write the leave count details in the json file with the request """
    try:
        folder_path = Path(folder_path)

        file_data = []
        for file_path in folder_path.iterdir():
            if (
                file_path.is_file()
                and file_path.suffix.lower() == ".json"
                and file_path.name != "leave_calc.json"
            ):
                file_data.append((file_path, read_file(folder_path, file_path.name)))

        required_keys = ["employee_name", "employee_id", "leave_type", "start_date", "end_date", "reason"]

        output_folder_path = Path(__file__).resolve().parent / "output"
        output_folder_path.mkdir(parents=True, exist_ok=True)
        write_file_path = Path(f"{output_folder_path}/leave_calc.json")
        existing_data = []

        for file_path, d in file_data:
            if not isinstance(d, dict):
                print(f"Invalid JSON or JSON object is unreadable in {file_path.name}!")
                continue

            missing_keys = set(required_keys) - set(d)
            if missing_keys:
                print(f"Missing keys in {file_path.name}: {sorted(missing_keys)}")
                continue

            try:
                leave_days = leave_days_calc(
                    date.fromisoformat(d["start_date"]),
                    date.fromisoformat(d["end_date"])
                )
            except (TypeError, ValueError) as err:
                print(f"{file_path.name}: {err}")
                continue

            if leave_days is not None:
                d["leave_days"] = leave_days
                existing_data.append(d)

        with write_file_path.open("w", encoding="utf-8") as file:
            json.dump(existing_data, file, indent=4)

        print(f"Leave Count are updated in {write_file_path.name}!")
        
    except Exception as err:
        print(err)
        return None
                

def main() -> None:
    """ calculate the leave count and write in the json file based on the json files"""
    try:
        folder_path = Path(__file__).resolve().parent / "leave_requests"

        update_leave_count(folder_path)

    except Exception as err:
        print(err)
        exit()
        

if __name__ == "__main__":
    main()