#1
class Car:
    def  __init__(self, model, year):
        self.model = model
        self.year = year

    def display_info(self): 
        print(f"Car Model: {self.model}, Year: {self.year}")

car1 = Car("bwm", 2014)
car1.display_info()
#2
class laptop:
    def __init__(self, year, name):
        self.year = year
        self.name = name
        
    def display_info (self):
        print(f"name: {self.name}, year: {self.year}")

laptop1 = laptop(2020,"macbook")
laptop1.display_info()
#3
class Phone: 
    def __init__(self, model , brand):
        self.model = model 
        self.brand = brand 

    def display_info (self):
        print(f"model: {self.model}, brand: {self.brand}")

Phone1 = Phone("13 pro","iphone")
Phone1.display_info()
#4
class student:
    def __init__(self, name, age):
        self.name = name 
        self.age = age

        def display_info(self):
            print(f"name: {self.name}, age: {self.age}")

student1 = student("john", 20)
student1.display_info() 
#5
class player:
    def __init__(self, lvl, score):
        self.lvl = lvl 
        self.score = score

    def display_info(self):
        print(f"lvl: {self.lvl}, score: {self.score}")

player1 = player(5, 100)
player1.display_info() 