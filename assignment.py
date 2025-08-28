# =========================================
# 🏗️ Assignment 1: Design Your Own Class
# =========================================

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")
    
    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"{self.brand} {self.model} charged to {self.battery}% 🔋")


# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system
    
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮 with {self.cooling_system} cooling system!")


# Test Assignment 1
print("===== Assignment 1: Smartphone Classes =====")
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", 80)
phone2 = GamingPhone("Asus", "ROG Phone 7", "512GB", 60, "Liquid")

phone1.make_call("0723456789")
phone2.play_game("Call of Duty Mobile")
phone2.charge(20)


# =========================================
# 🎭 Activity 2: Polymorphism Challenge
# =========================================

class Vehicle:
    def move(self):
        print("The vehicle moves 🚙")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Test Activity 2
print("\n===== Activity 2: Polymorphism Challenge =====")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
