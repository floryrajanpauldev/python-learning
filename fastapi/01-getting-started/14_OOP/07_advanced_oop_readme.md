# Advanced OOP Concepts in Python

This README covers additional Object-Oriented Programming (OOP) concepts using our Banking Application.

## 1. Method Overriding

### What is Method Overriding?

Method overriding occurs when a child class provides its own implementation of a method that is already defined in its parent class.

The method name remains the same, but the child class changes its behavior.

### Example

**Parent Class – BankAccount.py**

```python
class BankAccount:
    def calculate_interest(self):
        print("Calculating bank account interest")
```

**Child Class – SavingsAccount.py**

```python
class SavingsAccount(BankAccount):
    def calculate_interest(self):
        print("Calculating savings account interest")
```

**Main.py**

```python
savings = SavingsAccount()

savings.calculate_interest()
```

Output:

```text
Calculating savings account interest
```

The child class overrides the parent's `calculate_interest()` method.

### Why do we use it?

- To provide specialized behavior in child classes.
- To customize inherited methods.
- To implement polymorphism.

---

## 2. Class Variables vs. Instance Variables

### What are Instance Variables?

Instance variables belong to a particular object.

Each object maintains its own values.

### Example

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
```

Creating objects:

```python
account1 = BankAccount("John", 1000)
account2 = BankAccount("Mary", 2000)

print(account1.balance)
print(account2.balance)
```

Output:

```text
1000
2000
```

Each account has its own balance and account holder.

### What are Class Variables?

Class variables belong to the class itself and are shared by instances unless an instance overrides the attribute.

### Example

```python
class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
```

Usage:

```python
account1 = BankAccount("John", 1000)
account2 = BankAccount("Mary", 2000)

print(account1.bank_name)
print(account2.bank_name)
print(BankAccount.bank_name)
```

Output:

```text
ABC Bank
ABC Bank
ABC Bank
```

Both objects can access the same class variable.

### Difference

| Instance Variable | Class Variable |
|---|---|
| Belongs to an object. | Belongs to the class. |
| Each object can have its own value. | Shared by instances by default. |
| Defined using `self`. | Defined directly inside the class. |
| Example: `self.balance` | Example: `bank_name` |

---

## 3. Instance Methods, Class Methods and Static Methods

Python supports three commonly used method types.

### A. Instance Methods

Instance methods operate on a particular object.

They use `self` as the first parameter.

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def check_balance(self):
        print(self.balance)
```

Usage:

```python
account = BankAccount("John", 1000)
account.check_balance()
```

### B. Class Methods

Class methods operate on the class itself.

They use `cls` as the first parameter and are decorated with `@classmethod`.

```python
class BankAccount:
    bank_name = "ABC Bank"

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
```

Usage:

```python
BankAccount.change_bank_name("XYZ Bank")

print(BankAccount.bank_name)
```

Output:

```text
XYZ Bank
```

Here, `cls` refers to the class `BankAccount`.

### C. Static Methods

Static methods do not require access to instance variables or class variables.

They are decorated with `@staticmethod`.

```python
class BankAccount:

    @staticmethod
    def validate_amount(amount):
        return amount > 0
```

Usage:

```python
print(BankAccount.validate_amount(500))
print(BankAccount.validate_amount(-100))
```

Output:

```text
True
False
```

### Difference

| Method | First Parameter | Decorator | Purpose |
|---|---|---|---|
| Instance Method | `self` | None | Works with an object. |
| Class Method | `cls` | `@classmethod` | Works with class-level data. |
| Static Method | None required | `@staticmethod` | Performs a related task without needing instance or class state. |

---

## 4. Properties (`@property` and `@setter`)

### What are Properties?

Properties allow us to access methods like attributes.

They are useful for controlling access to attributes and performing validation when values are retrieved or updated.

### Example

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")
```

Usage:

```python
account = BankAccount(1000)

print(account.balance)

account.balance = 1500

print(account.balance)
```

Output:

```text
1000
1500
```

Notice that we access `balance` like a regular attribute:

```python
account.balance
```

But Python internally calls the getter method.

When we assign a value:

```python
account.balance = 1500
```

Python calls the setter method.

### Why use properties?

- Control how attributes are accessed.
- Validate values before updating them.
- Keep a clean attribute-like interface.
- Avoid exposing internal implementation details.

---

## 5. Abstract Classes (`ABC` and `@abstractmethod`)

### What is an Abstract Class?

An abstract class is a class that cannot be instantiated directly when it contains abstract methods.

It defines a structure that child classes must follow.

Python provides the `abc` module to implement abstract classes.

### Example

```python
from abc import ABC, abstractmethod


class BankAccount(ABC):

    @abstractmethod
    def calculate_interest(self):
        pass
```

Here:

- `ABC` makes `BankAccount` an abstract base class.
- `@abstractmethod` marks a method that child classes must implement.

### Child Class

```python
class SavingsAccount(BankAccount):

    def calculate_interest(self):
        print("Calculating savings interest")
```

Usage:

```python
savings = SavingsAccount()
savings.calculate_interest()
```

Output:

```text
Calculating savings interest
```

Trying to create an object directly from `BankAccount` will raise a `TypeError`:

```python
account = BankAccount()
```

This is because the abstract method has not been implemented.

### Why use abstract classes?

- Enforce a common structure across child classes.
- Ensure required methods are implemented.
- Provide a common interface for different classes.

---

## 6. Dunder Methods (Magic Methods)

### What are Dunder Methods?

Dunder means Double Underscore.

These are special methods in Python that begin and end with double underscores.

Examples:

- `__init__`
- `__str__`
- `__repr__`
- `__len__`

Python calls these methods automatically in certain situations.

### A. `__str__()`

The `__str__()` method defines the user-friendly string representation of an object.

Example:

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def __str__(self):
        return f"{self.account_holder} has ${self.balance:.2f}"
```

Usage:

```python
account = BankAccount("John", 1000)

print(account)
```

Output:

```text
John has $1000.00
```

### B. `__repr__()`

The `__repr__()` method provides an unambiguous, developer-oriented representation of an object.

Example:

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def __repr__(self):
        return (
            f"BankAccount("
            f"account_holder={self.account_holder!r}, "
            f"balance={self.balance!r})"
        )
```

Usage:

```python
account = BankAccount("John", 1000)

print(repr(account))
```

Output:

```text
BankAccount(account_holder='John', balance=1000)
```

### Difference

| `__str__()` | `__repr__()` |
|---|---|
| User-friendly representation. | Developer-oriented representation. |
| Used by `str()` and `print()`. | Used by `repr()`. |
| Focuses on readability. | Focuses on an unambiguous representation. |

---

## 7. Multiple Inheritance and MRO

### What is Multiple Inheritance?

Multiple inheritance means a child class can inherit from more than one parent class.

### Example

Imagine a bank account can have notification functionality and transaction-history functionality.

```python
class Notification:
    def send_notification(self):
        print("Notification sent")


class TransactionHistory:
    def show_history(self):
        print("Displaying transaction history")


class BankAccount(Notification, TransactionHistory):
    pass
```

Usage:

```python
account = BankAccount()

account.send_notification()
account.show_history()
```

Output:

```text
Notification sent
Displaying transaction history
```

The `BankAccount` class inherits methods from both parent classes.

### What is MRO?

MRO stands for Method Resolution Order.

It determines the order in which Python searches for methods when a class uses inheritance.

Example:

```python
print(BankAccount.mro())
```

Python searches the class itself first, followed by its parent classes in the MRO.

We can also use:

```python
print(BankAccount.__mro__)
```

### Why is MRO important?

When multiple parent classes contain methods with the same name, Python needs a consistent order to decide which method to execute.

---

## Final Summary

| Concept | Meaning | Banking Example |
|---|---|---|
| Method Overriding | Child changes inherited method behavior. | Different interest calculations. |
| Class Variables | Data shared by instances. | Bank name. |
| Instance Variables | Data belonging to an object. | Account balance. |
| Instance Methods | Operate on an object. | `check_balance()` |
| Class Methods | Operate on class-level data. | `change_bank_name()` |
| Static Methods | Utility methods related to a class. | `validate_amount()` |
| Properties | Controlled attribute access. | `@property` for balance. |
| Abstract Classes | Define required behavior for child classes. | `BankAccount` requires interest calculation. |
| Dunder Methods | Special Python methods. | `__str__()` for account details. |
| Multiple Inheritance | Inherit from multiple parent classes. | Account inherits notification and history functionality. |
| MRO | Determines method lookup order. | Resolving methods from multiple parents. |

## Practice Suggestions

After understanding these concepts, practice them using the Banking Application:

1. Add a class variable called `bank_name`.
2. Add a class method to change the bank name.
3. Add a static method to validate deposit amounts.
4. Use `@property` to access and update the account balance.
5. Convert `BankAccount` into an abstract class.
6. Add `__str__()` to display account details.
7. Create a new class that demonstrates multiple inheritance.

**Goal:** Understand how these concepts work together and be able to explain why you used each one in your Banking Application.