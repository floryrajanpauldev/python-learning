# Inheritance in Python

## What is Inheritance?

Inheritance is an Object-Oriented Programming (OOP) concept in which one class inherits attributes and methods from another class.

It creates a hierarchy between classes and allows us to reuse existing code instead of writing the same code repeatedly.

In simple terms, **a child class can reuse the properties and behaviors of a parent class.**

## Parent Class and Child Class

- **Parent Class (Base Class):** The class whose attributes and methods are inherited.
- **Child Class (Derived Class):** The class that inherits attributes and methods from the parent class.

## Example: Banking Application

Imagine a bank offers two types of accounts:

1. Savings Account
2. Checking Account

Both accounts share common attributes and behaviors.

**Common attributes:**
- Account holder
- Account number
- Balance

**Common methods:**
- Deposit
- Check balance
- Withdraw

Instead of defining these attributes and methods separately in both classes, we can create a parent class called `BankAccount`.

### 1. Parent Class

```python
class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def check_balance(self):
        print(self.balance)
```

### 2. Child Class

We can create a `SavingsAccount` class that inherits from `BankAccount`.

```python
class SavingsAccount(BankAccount):
    pass
```

The syntax:

```python
class SavingsAccount(BankAccount):
```

means that `SavingsAccount` inherits from `BankAccount`.

The `pass` keyword means that we are not adding any new implementation to this class yet.

### 3. Creating an Object

```python
savings = SavingsAccount("John", "1001", 500)

savings.deposit(200)
savings.check_balance()
```

Output:

```text
700
```

Notice that we did not define the `deposit()` or `check_balance()` methods inside `SavingsAccount`.

The child class can use these methods because it inherits them from the parent class.

## Understanding `self` and `super()`

Both `self` and `super()` are commonly used when working with classes and inheritance, but they serve different purposes.

### 1. `self`

`self` refers to the current object (instance) of the class.

It is used to access the current object's attributes and methods.

It is also useful when differentiating between instance variables and parameters that have the same name.

Example:

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
```

Here:

- `account_holder` is the parameter passed to the constructor.
- `self.account_holder` is the instance attribute belonging to the current object.
- `self.balance` refers to the current object's balance.

### 2. `super()`

`super()` is used to access methods from the parent class, commonly to call its constructor (`__init__`) or reuse its methods.

It is especially useful when a child class needs to extend the functionality of its parent class.

Example:

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate
```

Here:

- `SavingsAccount` inherits from `BankAccount`.
- `super().__init__(account_holder, balance)` calls the parent class constructor.
- The parent constructor initializes `account_holder` and `balance`.
- `self.interest_rate` initializes an additional attribute specific to the child class.

Creating an object:

```python
savings = SavingsAccount("John", 500, 3.5)

print(savings.account_holder)
print(savings.balance)
print(savings.interest_rate)
```

Output:

```text
John
500
3.5
```

The child class reuses the parent's initialization and adds its own attribute.

### `self` vs. `super()`

| `self` | `super()` |
|---|---|
| Refers to the current object. | Provides access to the next class in the inheritance method resolution order (MRO). |
| Used to access the current object's attributes and methods. | Commonly used to call parent-class methods and constructors. |
| Helps distinguish instance attributes from parameters. | Helps reuse or extend inherited functionality. |
| Example: `self.balance` | Example: `super().__init__()` |

**Remember:**
- `self` refers to the current object.
- `super()` helps access inherited behavior from the parent class (more precisely, the next class in the MRO).

## Why Do We Use Inheritance?

1. **Code Reusability:** Reuse existing attributes and methods from a parent class.
2. **Avoid Duplication:** Write common functionality once instead of repeating it.
3. **Maintainability:** Changes to shared functionality can be made in the parent class.
4. **Extensibility:** Child classes can introduce their own attributes and methods.

## Parent Class vs. Child Class

| Parent Class | Child Class |
|---|---|
| Also called Base Class. | Also called Derived Class. |
| Contains common attributes and methods. | Inherits from the parent class. |
| Example: `BankAccount` | Example: `SavingsAccount` |

## Important Points

- A child class inherits attributes and methods from its parent class.
- A child class can have its own additional attributes and methods.
- A child class can override a parent method to provide its own implementation.
- Python supports multiple inheritance, where a class can inherit from more than one parent class.

## Summary

Inheritance allows us to create a hierarchy between classes and reuse code.

In our Banking Application:

- `BankAccount` is the Parent Class.
- `SavingsAccount` is a Child Class.
- `CheckingAccount` can also be a Child Class.
- Both child classes can reuse the attributes and methods defined in `BankAccount`.
- `self` refers to the current object.
- `super()` allows us to reuse inherited functionality.

**Remember:** Inheritance represents an *is-a* relationship. A SavingsAccount is a type of BankAccount.