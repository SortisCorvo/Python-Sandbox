class Restaurant:

    def __init__ (self, restaurant_name, cuisine_type):
        """初始化属性"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant (self):
        print (f"The name of the restaurant is: {self.restaurant_name}")
        print (f"The main cuisine served is: {self.cuisine_type}\n")

    def open_restaurant (self):
        print (f"The {self.restaurant_name} is open now!\n")

BellaNapoli = Restaurant ('Bella Napoli', 'Italian')
SakuraGarden = Restaurant ('Sakura Garden', 'Japanese')
TacoFiesta = Restaurant ('Taco Fiesta', 'Mexican')

BellaNapoli.describe_restaurant ()
SakuraGarden.describe_restaurant ()
TacoFiesta.describe_restaurant ()

BellaNapoli.open_restaurant ()
SakuraGarden.open_restaurant ()
TacoFiesta.open_restaurant ()

