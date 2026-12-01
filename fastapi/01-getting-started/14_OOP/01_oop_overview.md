# Object-Oriented Programming (OOP) in Python

## What is Object-Oriented Programming?

Object-Oriented Programming (OOP) is a programming paradigm based on the concept of **objects**.

Objects contain:
- **Data (Attributes):** What an object has or its state.
- **Code (Methods):** What an object does or its behavior.

OOP helps make applications more organized, reusable, scalable, and easier to maintain.

## 1. What Are Objects?

Objects can represent real-world things, such as:

- Trees
- Houses
- Dogs
- Cars
- Students

We can represent these objects in Python using classes.

### Example: Dog Object

A dog has both state and behavior.

**State (Attributes):** What the dog has.

- Legs: 4
- Ears: 2
- Age: 5
- Breed: Goldendoodle
- Color: Yellow

**Behavior (Methods):** What the dog does.

- Barking
- Eating
- Drinking
- Sleeping
- Running
- Walking

## 2. Primitive Data Types vs. Objects

We can define individual variables to represent a dog's properties:

```python
legs: int = 4
ears: int = 2
breed: str = "Goldendoodle"
age: int = 5
color: str = "Yellow"
```

However, these variables do not represent a complete Dog object. They are separate pieces of data.

To group the data and behavior together, we create a class.

## 3. Creating a Class

A **class** is a blueprint or template used to create objects.

Use the `class` keyword to define a class.

```python
class Dog:
    def __init__(self, breed: str, age: int, color: str):
        self.legs = 4
        self.ears = 2
        self.breed = breed
        self.age = age
        self.color = color

    def bark(self) -> None:
        print("Woof! Woof!")

    def eat(self) -> None:
        print("The dog is eating.")

    def sleep(self) -> None:
        print("The dog is sleeping.")
```

### Understanding the Code

- `class Dog`: Defines the Dog class.
- `__init__()`: A special method that initializes an object when it is created.
- `self`: Refers to the current object.
- Attributes: Store the object's data.
- Methods: Define the object's behavior.

## 4. Creating (Instantiating) an Object

Creating an object from a class is called **instantiation**.

```python
dog = Dog("Goldendoodle", 5, "Yellow")

print(dog.breed)
print(dog.age)
print(dog.color)
print(dog.legs)
print(dog.ears)
```

**Output:**

```text
Goldendoodle
5
Yellow
4
2
```

We can also call the object's methods:

```python
dog.bark()
dog.eat()
dog.sleep()
```

**Output:**

```text
Woof! Woof!
The dog is eating.
The dog is sleeping.
```

## 5. Creating Multiple Objects

A class can be used to create multiple objects with different data.

```python
dog1 = Dog("Goldendoodle", 5, "Yellow")
dog2 = Dog("German Shepherd", 3, "Black and Brown")

print(dog1.breed)
print(dog2.breed)
```

Each object has its own attribute values.

## 6. Importing a Class from Another File

We can organize our code into separate Python files.

**Dog.py**

```python
class Dog:
    def __init__(self, breed: str, age: int):
        self.breed = breed
        self.age = age

    def bark(self) -> None:
        print("Woof!")
```

**main.py**

```python
from Dog import Dog

dog = Dog("Goldendoodle", 5)

print(dog.breed)
dog.bark()
```

Using `from Dog import Dog` imports the Dog class from the `Dog.py` file.

## 7. The Four Pillars of OOP

Object-Oriented Programming has four main principles:

| Pillar | Description |
|---|---|
| Encapsulation | Bundles data and methods together and controls access to internal data. |
| Abstraction | Hides implementation details and exposes essential functionality. |
| Inheritance | Allows one class to reuse and extend another class. |
| Polymorphism | Allows different classes to implement the same method or interface in different ways. |

These four principles help developers build reusable, organized, and maintainable applications.

## Summary

- A class is a blueprint for creating objects.
- An object is an instance of a class.
- Attributes represent the state of an object.
- Methods represent the behavior of an object.
- `__init__()` initializes an object.
- `self` refers to the current instance.
- A class can create multiple objects.
- OOP has four pillars: Encapsulation, Abstraction, Inheritance, and Polymorphism.

**Reference:** [Python Classes Documentation](https://docs.python.org/3/tutorial/classes.html)