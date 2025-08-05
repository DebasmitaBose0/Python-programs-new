class Person:
    def set_age(self, age):
        self.age = age  

    def get_age(self):
        return self.age

p = Person()
p.set_age(25)
print(p.get_age())