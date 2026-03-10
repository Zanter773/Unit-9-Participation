class Dog:
    """A simple attempt to model a dog"""

    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f'{self.name} is sitting down.')
    
    def roll_over(self):
        """Simulate a dog rolling over in response to a command."""
        print(f'{self.name} rolled over!')

    def dog_class_func():
        """Prints something nice, no matter what dog it is."""
        print("Who's a good boy?")        

dog_King = Dog('King', 4)
dog_Buddy = Dog('Buddy', 1)

print(dog_King.name)

print(dog_Buddy.name)
print(f"{dog_Buddy.name} is a rambunctious little dog at {dog_Buddy.age}")

print(f"{dog_King.name} is still a puppy at age {dog_King.age}")

print(Dog.dog_class_func())

dog_King.sit()
dog_Buddy.roll_over()
