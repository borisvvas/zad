class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        

animal1 = Animal('Rex', 2)
print(animal1.name)
print(animal1.age)


class Dog(Animal):
    def __init__(self, name, age, color):
        Animal.__init__(self, name, age)
        self.color = color
dog2 = Dog('Bobi', 4, 'black')

def info(self):
    print(f'{self.name}, {self.age}, {self.color}')
print(info(dog2))