class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

class Student(Person):
    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")

class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")

student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)

print(f"Name: {student1.name}")
print(f"Age: {student1.get_age()}")
student1.study()
student1.role()

print()

print(f"Name: {teacher1.name}")
print(f"Age: {teacher1.get_age()}")
teacher1.teach()
teacher1.role()