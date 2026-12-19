from day1_functions import check_pass_status


def get_valid_marks(passing_marks=24):
    while True:
        raw = input("Enter marks (0-100): ").strip()
        try:
            marks = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if 0 <= marks <= 100:
            return marks
        print("Marks must be between 0 and 100.")


if __name__ == "__main__":
    marks = get_valid_marks()
    print(check_pass_status(marks))