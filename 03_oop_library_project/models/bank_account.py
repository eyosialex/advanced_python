"""BankAccount model demonstrating private balance encapsulation and validation."""


class BankAccount:
    """Represent a bank account with encapsulated private balance (`__balance`)."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Name-mangled private attribute

    def deposit(self, amount):
        """Add a positive amount to the account balance."""
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Deposit amount must be positive")

    def withdraw(self, amount):
        """Withdraw an amount if positive and within the current balance."""
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def get_balance(self):
        """Return the current account balance."""
        return self.__balance

    def Get_balance(self):
        """Backward-compatible alias for `get_balance()`."""
        return self.get_balance()


# Backward-compatible alias for earlier lowercase class name
bank_account = BankAccount
