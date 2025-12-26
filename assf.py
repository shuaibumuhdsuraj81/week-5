 #design your code challenge

class Smartphone:
    def __init__(self, model, year, camera):
        self.model = model
        self.year = year
        self.camera = camera
    def info(self):
        print("the smart phone is "+self.model+" with "+self.camera+" MP camera releaased in "+self.year+"")

phone_1 = Smartphone("infinix hot 50i", "2024", "48")
phone_2 = Smartphone("tecno spark 10pro", "2022", "60")
phone_3 = Smartphone("redmi 15c", "2025", "50")

print(phone_1.info())
print(phone_2.info())
print(phone_3.info())

#inheritance

class Android(Smartphone):
    pass

android_1 = Android("tecno camon 19", "2023", "64")
print(android_1.info())


#polymorphism
class Vehicle:
    def move(self):
        return "the vehicle is moving"
    
class Plane(Vehicle):
    def move(self):
        return "flying"
    
class Car(Vehicle):
    def move(self):
        return "driving"
    
class Train(Vehicle):
    def move(self):
        return "rails"
    
class Motorbike(Vehicle):
    def move(self):
        return "ride"
    
for vehicle in [Plane(), Car(), Train(), Motorbike()]:
    print(vehicle.move())