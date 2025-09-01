class Lorry:
    def move(self):
        print("The lorry is moving")
class Pickup:
    def move(self):
        print("The pickup is moving")
class tricycle:
    def move(self):
        print("The tricycle is moving")    
#polymorphism example
vehicles = [Lorry(), Pickup(), tricycle()]
for vehicle in vehicles:
    vehicle.move()            #same method different behavior
          