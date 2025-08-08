from employee import Veterinarian
from employee import Zookeeper


class Zoo:
    def __init__(self):
        self.enclosures = []
        self.employees = []

    def add_enclosure(self, enclosure):
        self.enclosures.append(enclosure)

    def hire_employee(self, employee):
        self.employees.append(employee)

    def daily_simulation(self):
        for enclosure in self.enclosures:
            for animal in enclosure:
                animal.age += 1
                animal.health -= 1
        
        for employee in self.employees:
            if isinstance(employee, Veterinarian):
                for enclosure in self.enclosures:
                    for animal in enclosure:
                        employee.perform_duty(animal)
            elif isinstance(employee, Zookeeper):
                if len(self.enclosures) >= 2:
                    from_enclosure = self.enclosures[0]
                    to_enclosure = self.enclosures[1]

                    if len(from_enclosure) > 1:
                        animal_to_move = from_enclosure.animals[0]
                        employee.perform_duty(animal_to_move, from_enclosure, to_enclosure)


    def __str__(self):
        zoo_status = ""
        for enclosure in self.enclosures:
            zoo_status += str(enclosure) + "\n"
            for animal in enclosure:
                zoo_status += f"{animal}\n"
        return zoo_status
        



        