
from TransactionHistory import TransactionHistory


class BankAccount:
    def __init__(self, account_holder, account_number, balance, account_type):
        # Encapsulated attributes
        self.__account_holder: str = account_holder
        self.__account_number: str = account_number
        self.__balance: float = balance
        self.__account_type: str = account_type

        # Composition: BankAccount HAS-A TransactionHistory
        self.transaction_history = TransactionHistory()

    # Getters
    def get_account_holder(self):
        return self.__account_holder

    def get_account_number(self):
        return self.__account_number

    def get_balance(self):
        return self.__balance

    def get_account_type(self):
        return self.__account_type

    # Setters
    def set_account_number(self, account_number):
        if len(account_number) >= 3:
            self.__account_number = account_number
        else:
            print("Invalid account number")

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.__balance += amount

        self.transaction_history.add_transaction("Deposit", amount)

        print(f"Deposited: ${amount:.2f}")
        print(f"Available balance: ${self.__balance:.2f}")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount

            self.transaction_history.add_transaction("Withdrawal", amount)

            print(f"Withdrawn: ${amount:.2f}")
            print(f"Available balance: ${self.__balance:.2f}")

    # Check balance
    def check_balance(self):
        print(f"Account balance: ${self.__balance:.2f}")

    # Transfer money
    def transfer_money(self, recipient_account, amount):
        if amount <= 0:
            print("Transfer amount must be greater than zero.")
            return

        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return

        if recipient_account is self:
            print("Cannot transfer money to the same account.")
            return

        self.__balance -= amount
        recipient_account.__balance += amount

        self.transaction_history.add_transaction("Transfer sent", amount)
        recipient_account.transaction_history.add_transaction(
            "Transfer received", amount
        )

        print(f"Successfully transferred ${amount:.2f}")
        print(f"Your remaining balance: ${self.__balance:.2f}")

    # Polymorphism: Child classes provide their own implementation
    def calculate_interest(self):
        raise NotImplementedError(
            "Child classes must implement calculate_interest()."
        )

    # Display transaction history
    def show_transaction_history(self):
        self.transaction_history.show_transactions()
