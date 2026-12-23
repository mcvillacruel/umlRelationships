class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

person1 = Person("Lina", 20)
print(f"Name: {person1.name}")
print(f"Age: {person1.get_age()}")

# Reflection: "Using get_age()" protects "__age" from accidental direct changes outside the class while allowing controlled access.
