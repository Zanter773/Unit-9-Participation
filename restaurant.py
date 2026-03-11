class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f'The restaurant is named {self.restaurant_name} and it sells {self.cuisine_type} food.')

    def open_restaurant(self):
        print(f'{self.restaurant_name} is open for business!')

    def set_number_served(self, customers):
        if customers >= self.number_served:
            self.number_served = customers
        else:
            print("You can't unserve a customer!")
    
    def increment_number_served(self, customers):
        self.number_served += customers

class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.iceCreamFlavors = ["Vanilla","Chocolate","Strawberry","Mint","Cookies and Cream"]

    def flavors(self, *args):
        print(f"At {self.restaurant_name}, we have this selection for our flavors: \n{self.iceCreamFlavors}")


# olive_Garden = Restaurant("Olive Garden", "Italian")
# dairy_Queen = IceCreamStand("Dairy Queen", "Ice Cream")

#print(olive_Garden.cuisine_type)
#print(olive_Garden.restaurant_name)
#print(olive_Garden.number_served)

#live_Garden.describe_restaurant()

#olive_Garden.open_restaurant()

#olive_Garden.set_number_served(20)
#olive_Garden.set_number_served(3)

#olive_Garden.increment_number_served(300)

#print(olive_Garden.number_served)

#print(dairy_Queen.flavors())

"""Not sure why the None appears"""