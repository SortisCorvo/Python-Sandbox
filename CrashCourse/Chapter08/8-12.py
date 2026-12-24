def sandwich_order (*t):
    print ("\nYour sandwich features: ", end = "")
    for to in t:
        print (f"{to}、 ", end = "")

sandwich_order ('White bread', 'Roast beef', 'Mozzarella', 'Lettuce', 'Ketchup')

sandwich_order ('White bread')

sandwich_order ('White bread', 'Roast beef', 'Mozzarella')