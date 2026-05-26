from operator import length_hint
#classes

class Student:
    school = "Green School"
    course= "Data sience"

    @classmethod
    def get_school(cls):
        return cls.school

    @classmethod
    def get_course(cls):
        return cls.course



print(Student.get_school())
print (Student.get_course())



class Lesson:
    school = "Amiss School"

    def instance_method(self):
        print("Instance method")


    @classmethod
    def class_method(cls):
        print("Class method:", cls.school)

    @staticmethod
    def static_method():
        print("Static method:")



obj = Lesson()



obj.instance_method()
Lesson.class_method()
Lesson.static_method()


numbers = [2, 4, 6, 8]
search = 6

for number in numbers:
    if number == search:
        print("Found")


#creating a list

students=["Baron","Brian", "ALfonce", "Gedion", "Derick"]
print(len(students))

for x in students:
    if x=="Alfonce":
        break
        print(x)
newlist=[z for z in students if "B" in z ]
print(newlist)
print(type(newlist))
newlist.append("Martin")
del newlist[1]
print(newlist)

students=["Baron","Brian", "ALfonce", "Gedion", "Derick"]
Parents=["George", "Peter", "James", "Henry"]
print(Parents)
Parents.pop(1)
print(Parents)

newlist.extend(students)
print(newlist)

if "Derick" in newlist:
    print("Yes,'Derick' is in the list")
else:
    print("'Derick' is not in the list")

#Creating a set of items
cars={"Toyota Land Cruiser", "Defender", "Audi", "BMW", "Ferrari", "Audi" }
Lorries={"Isuzu", "Toyota Land Cruiser", "Canter", "FAW", "MAN"}
print(cars)
print(Lorries)

vehicles=cars.union(Lorries)
print(vehicles)
Machines=cars.intersection(Lorries)
print("machine:",  Machines)


#creating a dictionary

Electronics= {
    "type":"Phone",
    "brand":"Samsung",
    "make":"S25 Ultra",
    "color":"red",
    "year": 2024

}
print(Electronics)
Electronics.update({"color":"green"})
print(Electronics)
Electronics.pop("year")
print(Electronics)
Electronics.clear()
print(Electronics)



#Dictionaries with classes

class Animals:
    def __init__(self, name, age, breed, color, price ):
        self.cow={
            "name":name,
            "age":age,
            "breed":breed,
            "color":color,
            "price":price


        }
    def display(self):
        print("cows details")
        print("name:", self.cow["name"])
        print("age:", self.cow["age"])
        print("breed:", self.cow["breed"])
        print("color:", self.cow["color"])
        print("price:", self.cow["price"])




c1= Animals("Feari", 5, "Jersey", "Black and white", 85000)
c1.display()

c1.display()


