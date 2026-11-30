class BankAccount:
    def __init__(self, account_holder, account_number, balance, account_type):
        self.account_holder:str =account_holder
        self.account_number: int=account_number
        self.balance:int=balance
        self.account_type:str= account_type

    def deposit(self):
        print(f'deposited {self.balance}')

    def withdraw(self):
        print(f'Withdrawal {self.balance}')

    def check_balance(self):
        print(f'Check Balance {self.balance}')

    def transfer_money(self):
         print(f'Transfer Money {self.balance}')