# Encapsulation in Python

## What is Encapsulation?

Encapsulation is an Object-Oriented Programming (OOP) concept that combines data (attributes) and the methods that operate on that data within a class.

It also helps control how the data is accessed and modified.

In simple terms, **Encapsulation protects an object's data by controlling access to its attributes.**

## Example: Banking Application

Our `BankAccount` class has the following attributes:

- `account_holder`
- `account_number`
- `balance`
- `account_type`

These attributes can be accessed and modified directly if they are public.

For example:

```python
bank_account.account_number = "900"
```

This allows someone to change the account number directly.

## Making Attributes Private

In Python, we can use double underscores (`__`) before an attribute name to trigger name mangling.

```python
class BankAccount:
    def __init__(self, account_holder, account_number, balance, account_type):
        self.__account_holder = account_holder
        self.__account_number = account_number
        self.__balance = balance
        self.__account_type = account_type
```

Now, these attributes are not directly accessible using their original names.

For example:

```python
bank_account.account_number = "900"
```

This does not change the private attribute `__account_number`. Instead, it creates a separate public attribute called `account_number`.

Similarly, trying to access `bank_account.__account_number` will not work normally.

**Important:** Python does not enforce strict private access. Double underscores use name mangling to discourage direct access and prevent accidental changes.

## Getters and Setters

If we want to read or modify private attributes, we can use getter and setter methods.

### Getter

A getter retrieves the value of a private attribute.

```python
def get_account_number(self):
    return self.__account_number
```

Usage:

```python
print(bank_account.get_account_number())
```

### Setter

A setter updates the value of a private attribute. We can also add validation before allowing the change.

```python
def set_account_number(self, account_number):
    if len(account_number) >= 3:
        self.__account_number = account_number
    else:
        print("Invalid account number")
```

Usage:

```python
bank_account.set_account_number("900")
```

Instead of modifying the attribute directly, we use a method to control the update.

## Why Do We Use Encapsulation?

1. **Data protection:** Helps prevent accidental changes to important attributes.
2. **Controlled access:** Allows us to decide how data can be read or modified.
3. **Validation:** We can validate values before updating attributes.
4. **Maintainability:** Keeps data and the methods that manage it together.

## Abstraction vs. Encapsulation

| Abstraction | Encapsulation |
|---|---|
| Hides implementation details. | Controls access to data. |
| Focuses on what an object does. | Focuses on protecting and managing its data. |
| Example: Calling `deposit()` without knowing its internal logic. | Example: Using a setter to update the private account number. |

## Summary

Encapsulation means bundling data and methods together and controlling access to the data.

In Python:
- Public attributes: `account_number`
- Name-mangled attributes: `__account_number`
- Getter: Retrieves a private attribute.
- Setter: Updates a private attribute with optional validation.

**Remember:** Double underscores do not make attributes completely unchangeable. They help restrict accidental direct access, while getters and setters provide controlled access.