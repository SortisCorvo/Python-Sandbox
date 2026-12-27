class Restaurant:

    def __init__ (self, restaurant_name, cuisine_type):
        """初始化属性"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant (self):
        print (f"The name of the restaurant is: {self.restaurant_name}")
        print (f"The main cuisine served is: {self.cuisine_type}\n")

    def open_restaurant (self):
        print (f"The {self.restaurant_name} is open now!\n")

    def set_number_served (self, number):
        self.number_served = number
        print (f"Now there are {self.number_served} customers dining.\n")

    def increment_number_served (self, number):
        self.number_served += number
        print (f"Today there are {self.number_served} customers dining in total.")

class IceCreamStand (Restaurant):

    def __init__ (self, restaurant_name, cuisine_type):
        super ().__init__ (restaurant_name, cuisine_type)
        self.flavors = ['Vanila', 'Chocolate', 'Strawberry', 'Matcha', 'Mango', 'Coffee', 'Blueberry']

    def showflavors (self):
        print ("The ice cream flavors available at our shop are: ", end = "")
        for flavor in self.flavors:
            print (f'{flavor} ', end = "")

IceCreamStand = IceCreamStand ('Sweet Dream', 'Ice Cream')
IceCreamStand.showflavors ()