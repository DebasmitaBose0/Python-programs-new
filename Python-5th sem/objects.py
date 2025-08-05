class Dog:
    species = "Canine"  # Class attribute

    def __init__(self, name, age): #self is used to refer to the current object of the class, __init__ is the constructor
        self.name = name  
        self.age = age  

dog1 = Dog("Buddy", 3)

print(dog1.name) 
print(dog1.species)