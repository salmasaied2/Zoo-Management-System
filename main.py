from animal import Animal, Lion, Penguin, Snake, Bird, Fish, FlyingFish
from employee import  Veterinarian, Zookeeper
from enclosure import Enclosure
from zoo import Zoo

z1 = Zoo() 

lion = Lion("Simba", 5, 80) 
bird = Bird("Tweety", 2, 60)
penguin = Penguin("Pingu", 3, 70) 
snake = Snake("Nagini", 4, 75) 
fish = Fish("Nemo", 1, 65)
lion2 = Lion("Nala", 4, 85)
penguin2 = Penguin("Skipper", 2, 90)
snake2 = Snake("Kaa", 3, 78)
fish2 = Fish("Dory", 2, 60)
bird2 = Bird("Zazu", 5, 88)
fly_fish = FlyingFish("Finny", 2, 70)


savanna = Enclosure("Savanna Zone")
aquarium = Enclosure("Aquatic Zone")
cold_zone = Enclosure("Cold Zone")

savanna.add_animal(lion)
savanna.add_animal(snake)
savanna.add_animal(lion2)
savanna.add_animal(snake2)

aquarium.add_animal(fish)
aquarium.add_animal(fish2)
aquarium.add_animal(fly_fish)

cold_zone.add_animal(penguin)
cold_zone.add_animal(bird)
cold_zone.add_animal(penguin2)
cold_zone.add_animal(bird2)


z1.add_enclosure(savanna)
z1.add_enclosure(aquarium)
z1.add_enclosure(cold_zone)

vet = Veterinarian("Dr. Sarah") 
keeper = Zookeeper("John") 


z1.hire_employee(vet)
z1.hire_employee(keeper)

print("Zoo status before simulation:\n")
print(z1)

z1.daily_simulation()

print("\nZoo status after simulation:\n")
print(z1)