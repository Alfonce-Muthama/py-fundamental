


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print("eats")

    def walk(self):
        self.eat()
        print("walks")

    def run(self):
       return print("runs")

    def age(self):
        print("age")
class Student(Person):
    def __init__(self, name, age):
        Person.__init__(self, name, age)

p= Person("James", 30)
s= Student("James", 30)

print(s.name, s.age)
print(p.name, p.age)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age










