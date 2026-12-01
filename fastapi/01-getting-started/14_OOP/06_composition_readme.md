# Composition in Python

## What is Composition?

Composition is an Object-Oriented Programming (OOP) concept in which a class contains one or more objects of another class as instance variables.

It allows us to build complex objects by combining smaller objects that have their own responsibilities.

In simple terms, **one class contains and uses an object of another class.**

Composition represents a **HAS-A relationship**.

## Example: Banking Application

Imagine our Banking Application needs to maintain a transaction history for every bank account.

A bank account has a transaction history.

Instead of implementing all transaction-history functionality inside the `BankAccount` class, we can create a separate class called `TransactionHistory`.

### 1. Create the TransactionHistory Class

This class is responsible for storing and displaying transactions.

```python
class TransactionHistory:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": amount
        }

        self.transactions.append(transaction)

    def show_transactions(self):
        for transaction in self.transactions:
            print(
                f"{transaction['type']}: "
                f"${transaction['amount']:.2f}"
            )
```

### 2. Use TransactionHistory Inside BankAccount

Now our `BankAccount` class can contain an instance of `TransactionHistory`.

```python
from TransactionHistory import TransactionHistory


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

        # Composition: BankAccount HAS-A TransactionHistory
        self.transaction_history = TransactionHistory()

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
            return

        self.balance += amount

        self.transaction_history.add_transaction(
            "Deposit", amount
        )

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
            return

        if amount > self.balance:
            print("Insufficient balance")
            return

        self.balance -= amount

        self.transaction_history.add_transaction(
            "Withdrawal", amount
        )

    def show_transaction_history(self):
        self.transaction_history.show_transactions()
```

### 3. Create an Object

```python
bank_account = BankAccount("John Smith", 1000)

bank_account.deposit(500)
bank_account.withdraw(200)

bank_account.show_transaction_history()
```

Output:

```text
Deposit: $500.00
Withdrawal: $200.00
```

## Understanding Composition

Look at this line:

```python
self.transaction_history = TransactionHistory()
```

Here:

- `TransactionHistory()` creates an object of the `TransactionHistory` class.
- `self.transaction_history` stores that object inside the `BankAccount` object.
- The `BankAccount` object can now use the methods provided by `TransactionHistory`.

For example:

```python
self.transaction_history.add_transaction("Deposit", amount)
```

We are calling a method belonging to another object.

This is composition!

## Why Do We Use Composition?

1. **Code Reusability:** A class can reuse functionality from another class.
2. **Separation of Responsibilities:** Each class handles a specific responsibility.
3. **Modularity:** We can modify transaction-history functionality without changing the entire BankAccount class.
4. **Flexibility:** We can combine different objects to build more complex functionality.

## Composition vs. Inheritance

| Composition | Inheritance |
|---|---|
| Represents a HAS-A relationship. | Represents an IS-A relationship. |
| One class contains an object of another class. | One class inherits from another class. |
| Example: BankAccount has a TransactionHistory. | Example: SavingsAccount is a BankAccount. |
| Combines functionality from different objects. | Reuses and extends functionality from a parent class. |

## Summary

Composition allows us to create complex objects by combining objects from different classes.

In our Banking Application:

- `BankAccount` is one class.
- `TransactionHistory` is another class.
- `BankAccount` creates and stores a `TransactionHistory` object.
- The account uses that object to record and display transactions.

**Remember:** Inheritance is an IS-A relationship, while Composition is a HAS-A relationship.
The key concept to remember:
Previously, BankAccount handled everything about the account.
Now, BankAccount delegates transaction-history responsibilities to a separate TransactionHistory object.

That is composition!

One additional benefit: if you later want to change how transactions are stored or displayed, you can modify TransactionHistory.py without rewriting your banking operations.