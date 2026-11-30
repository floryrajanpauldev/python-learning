# Constructors in Python

## What is a Constructor?

A constructor is used when creating an object of a class.

In Python, the `__init__()` method initializes an object's attributes with the values provided when the object is created.

It allows us to initialize an object with default values or values passed as arguments.

## 1. The `__init__()` Method

The `__init__()` method is automatically called when an object is instantiated.

```python
class BankAccount:
    def __init__(self):
        print("Bank account initialized")


bank_account = BankAccount()
```

**Output:**

```text
Bank account initialized
```

Here:
- `BankAccount` is the class.
- `bank_account` is the object.
- `__init__()` initializes the object.

## 2. Types of Constructors

### A. Default / Empty Constructor

A class without an explicitly defined `__init__()` method inherits the default initializer from Python's object class.

```python
class BankAccount:
    pass


bank_account = BankAccount()
```

### B. No-Argument Constructor

A no-argument constructor is explicitly defined without additional parameters (except `self`).

```python
class BankAccount:
    def __init__(self):
        self.balance = 0


bank_account = BankAccount()

print(bank_account.balance)
```

**Output:**

```text
0
```

### C. Parameterized Constructor

A parameterized constructor accepts values when creating an object.

```python
class BankAccount:
    def __init__(self, account_holder, account_number, balance, account_type):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.account_type = account_type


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
```

**Output:**

```text
John Smith
007
0
checking
```

## 3. Understanding `self`

`self` refers to the current instance (object) of the class.

It allows us to access and assign attributes belonging to that particular object.

For example:

```python
self.account_holder = account_holder
```

- `self.account_holder` is the object's attribute.
- `account_holder` is the value passed into the constructor.

## 4. Why Use Constructors?

- Initialize objects with data.
- Assign default values to attributes.
- Avoid manually setting each attribute after creating an object.
- Create multiple objects with different values.
- Make classes easier to reuse and maintain.

## Summary

- `__init__()` initializes an object.
- It is automatically called when an object is created.
- `self` refers to the current instance.
- A no-argument constructor initializes an object without additional arguments.
- A parameterized constructor accepts values during object creation.
- `BankAccount()` creates an object and triggers its initialization.

**Reference:** [Python Classes – Official Documentation](https://docs.python.org/3/tutorial/classes.html)