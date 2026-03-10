class Car:
    """A Simple attempt to represent a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car"""
        self.make = make
        self.model = model
        self.year = year
        self.odameter_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f'{self.year} {self.make} {self.model}'
        return long_name.title()
    
    def read_odameter(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odameter_reading} miles on it.")

    def update_odameter(self, mileage):
        """
        Sets the odameter reading to the given value
        Rejects the change if it attempts to roll back the values
        """
        if mileage >= self.odameter_reading:
            self.odameter_reading = mileage
        else:
            print("You can't rollback an odameter!")
            
    def increment_odameter(self,miles):
        """Add the given amount to the odameter"""
        self.odameter_reading += miles

    def fill_gas_tank(self):
        """Represents filling the gas tank."""
        print(f'Filling the gas tank on my {self.get_descriptive_name()}')

class electricCar(Car):
    """Reresent aspect of a car, specific to electric vehicles"""

    def __init__(self, make, model, year):
        super().__init__(make, model, year)

    def describe_battery(self):
        """Print a statement describing the battery size"""
        print(f'This car has a {self.battery_Size}-KWH battery.')
    
    def fill_gas_tank(self):
        """Electric cars don't have gas tanks"""
        print("This car doesn't have a gas tank.")

my_new_car = Car('subaru', 'impreza Wrx hatchback', '2002')
print(my_new_car.get_descriptive_name())
my_new_car.read_odameter()
my_new_car.update_odameter(5)
my_new_car.update_odameter(2)
my_new_car.read_odameter()