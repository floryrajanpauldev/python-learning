# Abstraction in Python

## What is Abstraction?

Abstraction is one of the four pillars of Object-Oriented Programming (OOP).

**Abstraction means hiding internal implementation details and exposing only the essential functionality to the user.**

The user knows what an object can do without needing to understand how it works internally.

## 1. Real-Life Example: Flashlight

Think about a flashlight.

A flashlight has:
- An ON button.
- An OFF button.

When we press the ON button, the flashlight turns on.

We don't need to understand the internal electrical components, wiring, or circuitry to use it.

The flashlight hides its internal implementation and exposes simple controls.

This is abstraction.

## 2. Abstraction in a Banking Application

Consider a banking application.

A bank account provides methods such as:

- `deposit()`
- `withdraw()`
- `check_balance()`
- `transfer_money()`

A customer only needs to call the appropriate method.

For example:

```python
bank_account = BankAccount()

bank_account.deposit()
bank_account.withdraw()
bank_account.check_balance()
```

The customer does not need to understand the internal implementation of each operation.

For example, when depositing money, the application may internally:

1. Validate the deposit amount.
2. Update the account balance.
3. Record the transaction.
4. Display a confirmation.

The customer only interacts with the `deposit()` method.

## 3. How Does Abstraction Work?

Abstraction separates what an object does from how it does it.

| What the user sees | What happens internally |
|---|---|
| `deposit()` | Validates and adds money to the balance |
| `withdraw()` | Checks the balance and subtracts money |
| `check_balance()` | Retrieves the current balance |
| `transfer_money()` | Validates and transfers money between accounts |

## 4. Abstraction vs. Encapsulation

Both are important OOP concepts, but they have different purposes.

| Abstraction | Encapsulation |
|---|---|
| Hides implementation details | Bundles data and methods together and controls access to data |
| Focuses on what an object does | Focuses on protecting and managing internal state |
| Exposes essential functionality | Controls how internal data is accessed or modified |

## 5. Benefits of Abstraction

- Hides unnecessary implementation details.
- Simplifies application usage.
- Reduces complexity.
- Improves code maintainability.
- Allows internal implementation to change without changing how users interact with the object.

## Summary

- Abstraction is one of the four pillars of OOP.
- It hides internal implementation details.
- It exposes only the necessary functionality.
- Users interact with methods without needing to understand their internal logic.
- Creating methods alone does not automatically mean abstraction; hiding implementation behind a simple interface is the key idea.

**Real-life example:** We use a flashlight's ON and OFF buttons without understanding its internal electrical components.


