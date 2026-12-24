tourist = {}
a = True

while a:
    name = input ("Please enter your name: ")
    
    if name == 'quit':
        a = False
        break

    place = input ("If you could visit one place in the world, where would you go?\n")

    if place == 'quit':
        a = False
        break

    tourist[name] = place

for key, value in tourist.items ():
    print (f"{key} want go to the {value}.")



