# Name:Pakalapati Sahithi
# Roll No: 10939
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

"""
Menu-driven utility:
  (a) Recursive functions: Fibonacci, factorial, list sum, binary search
  (b) Default / keyword arguments and local vs global scope
  (c) Data pipeline using lambda, filter() and map()
"""

operations_count = 0            # global variable: total operations executed


# ---------- (a) Recursion ----------
def fibonacci(n):
    """Return the nth Fibonacci number (0, 1, 1, 2, 3, 5 ...)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def list_sum(numbers):
    """Sum of a list using recursion."""
    if not numbers:
        return 0
    return numbers[0] + list_sum(numbers[1:])


def binary_search(numbers, target, low, high):
    """Recursive binary search on a SORTED list. Returns index or -1."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    elif target < numbers[mid]:
        return binary_search(numbers, target, low, mid - 1)
    return binary_search(numbers, target, mid + 1, high)


def recursion_menu():
    global operations_count
    print("\n-- Recursive toolkit --")
    n = int(input("Enter n for Fibonacci and factorial (0-20): "))
    series = [fibonacci(i) for i in range(n + 1)]
    print("Fibonacci series :", series)
    print(f"Factorial of {n}  :", factorial(n))

    numbers = [int(x) for x in input("Enter a list of numbers (comma separated): ").split(",")]
    print("Recursive sum    :", list_sum(numbers))

    numbers.sort()
    print("Sorted list      :", numbers)
    target = int(input("Number to search for: "))
    index = binary_search(numbers, target, 0, len(numbers) - 1)
    print(f"Found at index {index}" if index != -1 else "Not found in the list")
    operations_count += 4


# ---------- (b) Arguments and scope ----------
def make_bill(item, price, quantity=1, discount=0):
    """Default arguments: quantity and discount are optional."""
    global operations_count          # use the global variable
    operations_count += 1
    total = price * quantity
    total -= total * discount / 100
    return f"{item}: {quantity} x {price} with {discount}% discount = {total:.2f}"


def scope_demo():
    x = "local value"                # local variable (exists only inside this function)
    print("  Inside function, x =", x)


def arguments_menu():
    global operations_count
    print("\n-- Default / keyword arguments and scope --")
    print(make_bill("Pen", 10))                                   # uses both defaults
    print(make_bill("Notebook", 50, 3))                           # positional argument
    print(make_bill("Bag", 800, discount=15))                     # keyword argument
    print(make_bill(item="Bottle", price=120, quantity=2, discount=10))   # all keywords

    x = "global value"
    scope_demo()
    print("  Outside function, x =", x)
    operations_count += 1
    print("Total operations executed so far:", operations_count)


# ---------- (c) Lambda, filter, map ----------
def pipeline_menu():
    global operations_count
    print("\n-- Data pipeline --")
    data = [float(x) for x in input("Enter numbers (comma separated, include some negatives): ").split(",")]

    non_negative = list(filter(lambda x: x >= 0, data))                    # clean negatives
    evens = list(filter(lambda x: x % 2 == 0, non_negative))               # extract evens
    discounted = list(map(lambda x: round(x * 0.90, 2), non_negative))     # 10% discount
    squared = list(map(lambda x: x ** 2, non_negative))                    # squares

    print("Original            :", data)
    print("After removing < 0  :", non_negative)
    print("Even numbers        :", evens)
    print("After 10% discount  :", discounted)
    print("Squared values      :", squared)
    operations_count += 1


def main():
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Recursive functions")
        print("2. Default / keyword arguments and scope")
        print("3. Lambda, filter and map pipeline")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                recursion_menu()
            elif choice == "2":
                arguments_menu()
            elif choice == "3":
                pipeline_menu()
            elif choice == "0":
                print("Total operations executed:", operations_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("  Invalid input, please enter numbers only.")


main()
