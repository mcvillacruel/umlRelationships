from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass

class GuidanceCounselor(Person):
    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is a guidance counselor")

counselor1 = GuidanceCounselor("Ms. Cruz", 38)
print(f"Name: {counselor1.name}")
print(f"Age: {counselor1.get_age()}")
counselor1.assist_students()
counselor1.role()