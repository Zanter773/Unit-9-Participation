class Battery:
    """A Simple attempt to describe a battery for an electric car."""
    def __init__(self,battery_Size=40):
        """Initialize battery attributes"""
        self.battery_Size = battery_Size
    
    def describe_battery(self):
        """Print a statement describing the battery size"""
        print(f'This car has a {self.battery_Size}-KWH battery.')
    
    def get_range(self):

        if self.battery_Size == 40:
            range = 150
        elif self.battery_Size == 65:
            range = 225
        
        print(f"This car can go about {range} miles on a full charge.")