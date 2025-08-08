from abc import ABC, abstractmethod
class Animal(ABC):
    def __init__(self, name, age, health):
        self.name = name
        self._age = age
        self._health = health

    @property
    def health(self):
        return self._health
    
    @health.setter
    def health(self,value):
        if 0 <= value <= 100:
            self._health = value

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self,value):
        if value >= 0:
            self._age = value

    @abstractmethod
    def make_sound(self):
        pass

    @classmethod
    def from_birth(self, name):
        return self(name = name, age = 0, health=100)
    
    @staticmethod
    def validate_species(species):
        validate_species = ["Lion", "Penguin", "Snake"]
        return species in validate_species

    def __str__(self):
        return f"{self.name}  Age:{self.age}, Health: {self.health}"

# ///////////////////////////// Sub classes /////////////////////////////

# /////////////////////////////// 1- first class //////////////////////////////
class Lion(Animal):
    def __init__(self, name, age, health):
        super().__init__(name, age, health)

    def make_sound(self):
        return "Roar"


# /////////////////////////////// 2- second class //////////////////////////////
class Penguin(Animal):
    def __init__(self, name, age, health):
        super().__init__(name, age, health)

    def make_sound(self):
        return "Honk"


# //////////////////////////////// 3- third class //////////////////////////////
class Snake(Animal):
    def __init__(self, name, age, health):
        super().__init__(name, age, health)
    
    def make_sound(self):
        return "Hiss"

# /////////////////////////////// 4- fourth class //////////////////////////////

class Bird(Animal):
    def __init__(self, name, age, health):
        super().__init__(name, age, health)
    def make_sound(self):
        return "Chirp"

# /////////////////////////////// 5- fifth class //////////////////////////////
class Fish(Animal):
    def __init__(self, name, age, health):
        super().__init__(name, age, health)
    def make_sound(self):
        return "Blub"

    
class FlyingFish(Fish, Bird):
    def make_sound(self):
        return "Blub-Chirp"
    
def feed(animal):
    if hasattr(animal, "health"):
        animal.health += 10
        print(f"{animal.name} has been fed.")


