class Employee:
    def __init__(self,name):
        self.name = name
        
    def perform_duty(self):
        pass 
        
# //////////////////////////////////Sub classses/////////////////////////
# //////////////////////////////////1- first sub class/////////////////////////

class Veterinarian(Employee):
    def __init__(self, name):
        super().__init__(name)

    def perform_duty(self, animal):
        if animal.health < 50:
            animal.health +=10
            animal.health = min(100, animal.health + 10)
            print(f"{self.name} treated {animal.name}")


# //////////////////////////////////2- second sub class/////////////////////////
class Zookeeper(Employee):
    def __init__(self, name):
        super().__init__(name)
    
    def perform_duty(self,animal, from_enclosure, to_enclosure):
        from_enclosure.animals.remove(animal)
        to_enclosure.animals.append(animal)
        print(f"{self.name} moved {animal.name}")
        

