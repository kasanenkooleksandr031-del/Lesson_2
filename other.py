class Human:
    def __init__(self, name):
        self.name = name


class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passengers_names(self):
        if self.passengers:
            print(f"Names of {self.brand} passengers:")
            for passenger in self.passengers:
                print(passenger.name)
        else:
            print(f"There are no passengers in {self.brand}")


mila = Human("Mila")
oksana = Human("Oksana")
alexander = Human("Alexander")
oleksandr = Human("Oleksandr")
kyrylo = Human("Kyrylo")
max = Human("Max")
alina = Human("Alina")

car = Auto("Honda")

car.add_passenger(mila, oksana, alexander, oleksandr, kyrylo, max, alina)
car.print_passengers_names()