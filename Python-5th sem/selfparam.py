class Dog:
    species = "Canine"  # class attribute(variable that is defined directly within a class, but outside of any methods)

    def __init__(self, name, age): # init func automatically initializes object attributes when obj is created
        self.name = name  
        self.age = age  