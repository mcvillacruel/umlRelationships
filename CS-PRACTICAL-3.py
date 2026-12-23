class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

class Student(Person):
    def study(self):
        print(f"{self.name} is studying")

student1 = Student("Lina", 20)
print(f"Name: {student1.name}")
print(f"Age: {student1.get_age()}")
student1.study()