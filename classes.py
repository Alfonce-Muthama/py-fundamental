from Methods import number


#Creating classes

class Animals:
    def __init__(self, name, age, color, breed, weight):
        self.name = name
        self.age = age
        self.color = color
        self.breed = breed
        self.weight = weight

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_color(self):
        return self.color

    def get_breed(self):
        return self.breed

    def get_weight(self):
        return self.weight




class Students:
    def __init__(self, name, age,course):

        self.name = name
        self.age = age
        self.course= course


    def display_info(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("course: ", self.course)


class Checklist(Students):
    pass
