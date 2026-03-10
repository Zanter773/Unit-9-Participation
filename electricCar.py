from car import Car
from battery import Battery

class electricCar(Car):
    """Reresent aspect of a car, specific to electric vehicles"""

    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()

    def fill_gas_tank(self):
        """Electric cars don't have gas tanks"""
        print("This car doesn't have a gas tank.")