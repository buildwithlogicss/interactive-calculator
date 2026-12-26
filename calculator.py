CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "c_to_f_scale": 9 / 5,
    "c_to_f_offset": 32,
}


def read_number(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            return float(user_input)
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * CONVERSION_FACTORS["c_to_f_scale"]) + CONVERSION_FACTORS["c_to_f_offset"]


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


def convert_units():
    print("\n--- Unit Conversions ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Kilograms to Pounds")

    choice = input("Choose a conversion (1-3): ").strip()

    if choice == "1":
        km = read_number("Enter distance in km: ")
        print(f"Result: {km_to_miles(km):.4f} miles")
    elif choice == "2":
        celsius = read_number("Enter temperature in Celsius: ")
        print(f"Result: {celsius_to_fahrenheit(celsius):.2f} °F")
    elif choice == "3":
        kg = read_number("Enter weight in kg: ")
        print(f"Result: {kg_to_pounds(kg):.4f} pounds")
    else:
        print("Invalid conversion choice. Returning to main menu.")


def main():
    while True:
        print("\n=== Interactive Calculator & Unit Converter ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert units")
        print("6. Quit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", subtract(a, b))
            elif choice == "3":
                print("Result:", multiply(a, b))
            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":
            convert_units()

        elif choice == "6":
            print("Thank you! Goodbye.")
            break

        else:
            print("Invalid choice! Enter 1 to 6.")


if __name__ == "__main__":
    main()