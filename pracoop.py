class Vehicle:
    def __init__(self,color,brand):
        self.color=color
        self.brand=brand
    def action(self):
        print('drive')
        print(self.brand)
        print(self.color)
class Bike(Vehicle):
    def action(self):
        print("bike ride")
class Car(Vehicle):
    def action(self):
        print("car drive")
car1=Vehicle("red","honda")
# car2=Vehicle("blue","toyota")
car1.action()
# car2.action()
bike1=Bike("black","honda")
bike1.action()
car1=Car("red","honda city")
car1.action()