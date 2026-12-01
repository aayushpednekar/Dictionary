class vehicle:
    def Vehicle(self):
        print("inside vehicle class")

class car(vehicle):
    def Car(self):
        print("inside car class")

class sports_car(car):
    def Sports_Car(self):
        print("inside sports car class")

s_car = sports_car()
s_car.Vehicle()