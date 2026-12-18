# Name: Pakalapati Sahithi
# Roll No: 10939
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

"""
Menu-driven console program:
  (a) Prime factors and prime check
  (b) Armstrong and Palindrome verification
  (c) GCD / LCM calculation
  (d) Nested-loop numeric pyramid
"""


def get_int(prompt):
    """Keep asking until the user types a valid whole number (type casting + validation)."""
    while True:
        try:
            return int(input(prompt))      # explicit type casting: str -> int
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    """Return the list of prime factors of n."""
    factors = []
    divisor = 2
    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors


def option_prime():
    n = get_int("Enter a number (2 or more): ")
    if n < 2:
        print("  Number must be 2 or more.")
        return
    print(f"  Is {n} prime?       ", "Yes" if is_prime(n) else "No")
    print(f"  Prime factors of {n}:", prime_factors(n))


def option_armstrong_palindrome():
    n = get_int("Enter a positive number: ")
    if n < 0:
        print("  Please enter a positive number.")
        return

    digits = str(n)
    power = len(digits)

    # Armstrong: sum of each digit raised to the number of digits equals the number
    total = 0
    for d in digits:
        total += int(d) ** power
    print(f"  Armstrong number? {'Yes' if total == n else 'No'}  (digit power sum = {total})")

    # Palindrome: reads the same forwards and backwards
    print(f"  Palindrome?       {'Yes' if digits == digits[::-1] else 'No'}")


def option_gcd_lcm():
    a = get_int("Enter first number : ")
    b = get_int("Enter second number: ")
    if a <= 0 or b <= 0:
        print("  Both numbers must be positive.")
        return

    x, y = a, b
    while y != 0:               # Euclid's algorithm using the % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd        # LCM = (a * b) / GCD
    print(f"  GCD of {a} and {b} = {gcd}")
    print(f"  LCM of {a} and {b} = {lcm}")


def option_pyramid():
    rows = get_int("Enter number of rows: ")
    if rows <= 0:
        print("  Rows must be at least 1.")
        return
    for i in range(1, rows + 1):                 # outer loop: each row
        print(" " * (rows - i), end="")          # leading spaces
        for j in range(1, i + 1):                # inner loop: numbers going up
            print(j, end="")
        for j in range(i - 1, 0, -1):            # inner loop: numbers coming down
            print(j, end="")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD & LCM")
        print("4. Numeric pyramid")
        print("5. (Reserved for a future option)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice. Try again.")
            continue                              # continue: re-prompt the menu

        if choice == "0":
            print("Goodbye!")
            break                                 # break: exit the loop
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            pass                                  # pass: placeholder for a future feature
            print("  This option is coming soon.")


main()
