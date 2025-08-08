from animal import Animal


class Enclosure:
    def __init__(self, name):
        self.name = name
        self.animals = []

    def __add__(self, other):
        new_enclosure = Enclosure(self.name + "-" + other.name)
        new_enclosure.animals = self.animals + other.animals
        return new_enclosure
    
    def add_animal(self, animal):
        if isinstance(animal, Animal):
             self.animals.append(animal)
    
    def __len__(self):
        return len(self.animals)
    
    def __iter__(self):
        return iter(self.animals)
    
    def __str__(self):
        return f"Enclosure {self.name} has {len(self)} animals."
