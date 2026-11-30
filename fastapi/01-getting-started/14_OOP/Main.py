from BankAccount import *


#parameter constructor
bank_account = BankAccount(
    account_holder="John Smith",
    account_number="007",
    balance=0,
    account_type="checking"
)

print(bank_account.account_holder)
print(bank_account.account_number)
print(bank_account.balance)
print(bank_account.account_type)
bank_account.deposit()
