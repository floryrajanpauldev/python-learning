# Polymorphism in Python

## What is Polymorphism?

Polymorphism is an Object-Oriented Programming (OOP) concept that means **many forms**.

It allows different classes to use the same method name but provide different implementations.

In simple terms, the same method can behave differently depending on which object calls it.

## Example: Banking Application

Imagine our bank offers two types of accounts:

1. Savings Account
2. Checking Account

Both accounts can have a method called `calculate_interest()`.

However:
- A Savings Account earns interest.
- A Checking Account does not earn interest.

The method name is the same, but its behavior is different.

### 1. Parent Class

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def calculate_interest(self):
        pass
```

### 2. Child Classes

Each child class provides its own implementation of `calculate_interest()`.

```python
class SavingsAccount(BankAccount):
    def calculate_interest(self):
        interest = self.balance * 0.05
        print(f"Savings interest: {interest}")


class CheckingAccount(BankAccount):
    def calculate_interest(self):
        print("Checking accounts do not earn interest.")
```

### 3. Creating Objects

```python
savings = SavingsAccount("John", 1000)
checking = CheckingAccount("Mary", 2000)

savings.calculate_interest()
checking.calculate_interest()
```

Output:

```text
Savings interest: 50.0
Checking accounts do not earn interest.
```

Notice:

- Both objects call the same method: `calculate_interest()`.
- The `SavingsAccount` object calculates 5% interest.
- The `CheckingAccount` object displays a different message.

This is polymorphism!

## Polymorphism at Runtime

The behavior of a method depends on the actual object that calls it.

For example:

```python
accounts = [
    SavingsAccount("John", 1000),
    CheckingAccount("Mary", 2000)
]

for account in accounts:
    account.calculate_interest()
```

Python determines which version of `calculate_interest()` to execute based on the actual object at runtime.

We do not need to write separate code for each account type.

## Why Do We Use Polymorphism?

1. **Flexibility:** Different objects can respond differently to the same method call.
2. **Code Reusability:** We can write common code that works with different object types.
3. **Maintainability:** Each class manages its own behavior.
4. **Extensibility:** We can add new account types without changing the loop that processes all accounts.

## Important Points

- Polymorphism means many forms.
- Different classes can have methods with the same name.
- Each class can implement the method differently.
- Python determines which implementation to execute based on the object's actual type at runtime.
- Method overriding is one common way to achieve polymorphism in Python.

## Summary: Four Pillars of OOP

| Concept | Meaning | Banking Example |
|---|---|---|
| Encapsulation | Controls access to data. | Private account balance with getters and setters. |
| Abstraction | Hides implementation details. | Calling `deposit()` without knowing its internal logic. |
| Inheritance | Reuses attributes and methods from another class. | `SavingsAccount` inherits from `BankAccount`. |
| Polymorphism | Same method name, different behavior. | Each account implements `calculate_interest()` differently. |

**Remember:** Polymorphism allows us to call the same method on different objects and get different behaviors.