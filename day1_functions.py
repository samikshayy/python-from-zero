def check_pass_status(marks, passing_marks=24):
    if marks >= passing_marks:
        return "Passed!"
    return "Try again"


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


if __name__ == "__main__":
    print("Marks 30:", check_pass_status(30))
    print("Marks 23:", check_pass_status(23))
    print("25 C in F:", celsius_to_fahrenheit(25))
    print("Largest of (12, 45, 29):", largest_of_three(12, 45, 29))