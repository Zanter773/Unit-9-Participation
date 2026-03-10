class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'The restaurant is named {self.restaurant_name} and it sells {self.cuisine_type} food.')

    def open_restaurant(self):
        print(f'{self.restaurant_name} is open for business!')


olive_Garden = Restaurant("Olive Garden", "Italian")

print(olive_Garden.cuisine_type)
print(olive_Garden.restaurant_name)

olive_Garden.describe_restaurant()

olive_Garden.open_restaurant()