
from BankAccount import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance, interest_rate=0.05):
        super().__init__(
            account_holder=account_holder,
            account_number=account_number,
            balance=balance,
            account_type="savings"
        )

        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate

        print(f"Interest earned: ${interest:.2f}")
        return interest
