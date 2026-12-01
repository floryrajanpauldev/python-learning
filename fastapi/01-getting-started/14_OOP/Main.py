
from SavingsAccount import SavingsAccount
from CheckingAccount import CheckingAccount

# Create Savings Account
savings = SavingsAccount("John Smith", "001", 1000, 0.05)

# Create Checking Account
checking = CheckingAccount("Mary Johnson", "002", 2000)

print("----- Savings Account -----")

savings.check_balance()
savings.deposit(500)
savings.withdraw(200)
savings.calculate_interest()

print("\n----- Checking Account -----")

checking.check_balance()
checking.deposit(300)
checking.withdraw(100)
checking.calculate_interest()

print("\n----- Money Transfer -----")

savings.transfer_money(checking, 200)

print("\n----- Updated Balances -----")

savings.check_balance()
checking.check_balance()

print("\n----- Savings Transaction History -----")
savings.show_transaction_history()

print("\n----- Checking Transaction History -----")
checking.show_transaction_history()


"""
----- Savings Account -----
Account balance: $1000.00
Deposited: $500.00
Available balance: $1500.00
Withdrawn: $200.00
Available balance: $1300.00
Interest earned: $65.00

----- Checking Account -----
Account balance: $2000.00
Deposited: $300.00
Available balance: $2300.00
Withdrawn: $100.00
Available balance: $2200.00
Checking accounts do not earn interest.

----- Money Transfer -----
Successfully transferred $200.00
Your remaining balance: $1100.00

----- Updated Balances -----
Account balance: $1100.00
Account balance: $2400.00

"""