
from BankAccount import BankAccount


class CheckingAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance):
        super().__init__(
            account_holder=account_holder,
            account_number=account_number,
            balance=balance,
            account_type="checking"
        )

    def calculate_interest(self):
        print("Checking accounts do not earn interest.")
        return 0
