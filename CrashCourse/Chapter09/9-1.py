class Restaurant:

    def __init__ (self, restaurant_name, cuisine_type):
        """初始化属性"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant (self):
        print (f"The name of the restaurant is: {self.restaurant_name}")
        print (f"The main cuisine served is: {self.cuisine_type}")

    def open_restaurant (self):
        print (f"The {self.restaurant_name} is open now!")

restaurant = Restaurant ('Hello dish!', 'Chinese dish')
restaurant.describe_restaurant ()
restaurant.open_restaurant ()