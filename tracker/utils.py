from datetime import datetime

def validate_date(date_string):
    """Validates if a string matches YYYY-MM-DD format."""
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def get_valid_float(prompt):
    """Ensures the user provides a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Amount must be greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")