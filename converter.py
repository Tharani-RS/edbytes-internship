"""A simple unit converter using Python functions."""

# Conversion functions return numbers and do not print anything.
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


MENU = {
    "1": ("Celsius to Fahrenheit", celsius_to_fahrenheit, "F"),
    "2": ("Kilometres to miles", km_to_miles, "miles"),
    "3": ("Kilograms to pounds", kg_to_pounds, "pounds"),
}


def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        if not text:
            print("Input cannot be blank. Please enter a number.")
            continue
        try:
            return float(text)
        except ValueError:
            print("Invalid input. Please enter a valid number (for example, 12.5).")


def main():
    print("Unit converter practice. Type q to quit.")
    while True:
        for key, (label, _, _) in MENU.items():
            print(f"  {key}. {label}")
        choice = input("Choose 1-3 or q: ").strip().lower()

        if choice == "q":
            print("Goodbye.")
            break
        if choice not in MENU:
            print("Unknown choice. Please choose 1, 2, 3 or q.")
            continue

        label, convert, unit = MENU[choice]
        value = read_number("Enter the value to convert: ")
        result = convert(value)
        print(f"{result:.2f} {unit}")


if __name__ == "__main__":
    main()
