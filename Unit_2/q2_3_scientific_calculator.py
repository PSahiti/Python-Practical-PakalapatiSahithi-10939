# Name:Pakalapati Sahithi
# Roll No: 10939
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

"""
Scientific calculator using the math module with full exception handling:
try / except / else / finally, plus a custom exception (NegativeSqrtError).
"""

import math


class NegativeSqrtError(Exception):
    """Custom exception raised when the square root of a negative number is requested."""
    pass


history = []            # in-memory list of valid calculations
error_count = 0         # number of failed attempts

TWO_NUMBER_OPS = {"1": "Add", "2": "Subtract", "3": "Multiply", "4": "Divide", "5": "Power"}
ONE_NUMBER_OPS = {"6": "Square root", "7": "Log10", "8": "Sin",
                  "9": "Cos", "10": "Tan"}      # sin, cos, tan take the angle in degrees


def calculate(choice, a, b=None):
    """Perform the chosen operation and return the result."""
    if choice == "1":
        return a + b
    elif choice == "2":
        return a - b
    elif choice == "3":
        return a * b
    elif choice == "4":
        return a / b                        # may raise ZeroDivisionError
    elif choice == "5":
        return math.pow(a, b)               # may raise OverflowError
    elif choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot take the square root of a negative number.")
        return math.sqrt(a)
    elif choice == "7":
        return math.log10(a)                # raises ValueError if a <= 0
    elif choice == "8":
        return math.sin(math.radians(a))
    elif choice == "9":
        return math.cos(math.radians(a))
    elif choice == "10":
        return math.tan(math.radians(a))


def show_menu():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    for key, name in {**TWO_NUMBER_OPS, **ONE_NUMBER_OPS}.items():
        print(f"{key:>2}. {name}")
    print("11. Show history")
    print(" 0. Exit")


def main():
    global error_count
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        if choice == "11":
            print("\nHistory:", "(empty)" if not history else "")
            for i, entry in enumerate(history, start=1):
                print(f"  {i}. {entry}")
            continue

        try:
            if choice in TWO_NUMBER_OPS:
                a = float(input("Enter first number : "))
                b = float(input("Enter second number: "))
                result = calculate(choice, a, b)
                record = f"{TWO_NUMBER_OPS[choice]}({a}, {b}) = {result}"
            elif choice in ONE_NUMBER_OPS:
                a = float(input("Enter the number: "))
                result = calculate(choice, a)
                record = f"{ONE_NUMBER_OPS[choice]}({a}) = {result:.6f}"
            else:
                print("  Invalid choice.")
                continue

        except ValueError:
            error_count += 1
            print("  Error: invalid input or value outside the allowed domain (e.g. log of 0).")
        except ZeroDivisionError:
            error_count += 1
            print("  Error: division by zero is not allowed.")
        except OverflowError:
            error_count += 1
            print("  Error: the result is too large to calculate.")
        except NegativeSqrtError as err:
            error_count += 1
            print("  Error:", err)
        else:
            # runs only if no exception occurred
            history.append(record)
            print("  Result:", record)
        finally:
            # runs every time, whether or not an error occurred
            print(f"  [Audit] valid calculations: {len(history)} | errors: {error_count}")


main()
