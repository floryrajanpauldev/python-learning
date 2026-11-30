class Student:
    def __init__(self, name: str, age: int, grade: str):
        self.name = name
        self.age = age
        self.grade = grade

    def study(self) -> None:
        print(f"{self.name} is studying.")

    def display(self) -> None:
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")


student1 = Student("John", 16, "A")

student1.display()
student1.study()