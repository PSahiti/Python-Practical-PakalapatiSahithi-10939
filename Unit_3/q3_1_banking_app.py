# Name: Pakalapati Sahithi
# Roll No: 10939
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

"""
BankAccount class with:
  - private balance (__balance) and protected account number (_account_number)
  - class variables for total accounts and interest rate
  - deposit, withdraw (overdraft protection), transfer
  - @classmethod to update the interest rate, @staticmethod to validate account numbers
  - interactive menu to manage several accounts
"""


class BankAccount:
    total_accounts = 0          # class variable: number of accounts created
    interest_rate = 4.0         # class variable: bank interest rate (% per year)

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        self._account_number = account_number       # protected attribute
        self.holder_name = holder_name
        self.__balance = opening_balance            # private attribute
        self.transactions = []                      # transaction history
        BankAccount.total_accounts += 1
        self.transactions.append(f"Account opened with {opening_balance:.2f}")

    # ----- Read-only access to protected / private data -----
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ----- Core operations -----
    def deposit(self, amount):
        if amount <= 0:
            print("  Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.transactions.append(f"Deposited {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("  Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:                 # overdraft protection
            print(f"  Insufficient funds. Available balance: {self.__balance:.2f}")
            return False
        self.__balance -= amount
        self.transactions.append(f"Withdrew {amount:.2f}")
        return True

    def transfer(self, other_account, amount):
        """Move money from this account to another BankAccount object."""
        if self.withdraw(amount):
            other_account.deposit(amount)
            self.transactions.append(f"Transferred {amount:.2f} to {other_account.account_number}")
            other_account.transactions.append(f"Received {amount:.2f} from {self.account_number}")
            return True
        return False

    def show_history(self):
        print(f"\nTransaction history for {self.account_number} ({self.holder_name}):")
        for i, t in enumerate(self.transactions, start=1):
            print(f"  {i}. {t}")

    def __str__(self):
        return f"{self.account_number} | {self.holder_name:<12} | Balance: {self.__balance:.2f}"

    # ----- Class method and static method -----
    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        """A valid account number has exactly 6 digits."""
        return number.isdigit() and len(number) == 6


# ---------------- Interactive menu ----------------
accounts = {}       # account number -> BankAccount object


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("  Invalid amount.")
        return None


def find_account(prompt):
    number = input(prompt).strip()
    account = accounts.get(number)
    if account is None:
        print("  Account not found.")
    return account


def create_account():
    number = input("Enter new 6-digit account number: ").strip()
    if not BankAccount.validate_account_number(number):
        print("  Invalid account number. It must be exactly 6 digits.")
        return
    if number in accounts:
        print("  That account number already exists.")
        return
    name = input("Account holder name: ").strip()
    opening = read_amount("Opening balance: ")
    if opening is None or opening < 0:
        print("  Opening balance must be zero or more.")
        return
    accounts[number] = BankAccount(number, name, opening)
    print("  Account created successfully.")


def main():
    while True:
        print("\n===== BANKING MENU =====")
        print("1. Create account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Show account details and history")
        print("6. Update bank interest rate")
        print("7. List all accounts")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            acc = find_account("Account number: ")
            amount = read_amount("Amount to deposit: ")
            if acc and amount is not None and acc.deposit(amount):
                print("  Deposit successful.")
        elif choice == "3":
            acc = find_account("Account number: ")
            amount = read_amount("Amount to withdraw: ")
            if acc and amount is not None and acc.withdraw(amount):
                print("  Withdrawal successful.")
        elif choice == "4":
            source = find_account("From account number: ")
            target = find_account("To account number  : ")
            amount = read_amount("Amount to transfer: ")
            if source and target and amount is not None:
                if source is target:
                    print("  Cannot transfer to the same account.")
                elif source.transfer(target, amount):
                    print("  Transfer successful.")
        elif choice == "5":
            acc = find_account("Account number: ")
            if acc:
                print(acc)
                acc.show_history()
        elif choice == "6":
            rate = read_amount("New interest rate (%): ")
            if rate is not None and rate >= 0:
                BankAccount.update_interest_rate(rate)
                print(f"  Interest rate is now {BankAccount.interest_rate}%")
        elif choice == "7":
            print(f"\nTotal accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            for acc in accounts.values():
                print(" ", acc)
        elif choice == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("  Invalid choice.")


main()
