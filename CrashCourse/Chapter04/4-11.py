pizzas = ['Margherita', 'Pepperoni', 'Hawaiian']
friend_pizzas = pizzas[ : ]

pizzas.append ('BBQ chicken')
friend_pizzas.append ('Four cheese')

print (pizzas)
print (friend_pizzas)

print ("\nMy favourite pizzas are: ")
for pizza in pizzas:
    print (pizza)


print ("\nMy firend's favourite pizzas are: ")
for pizza in friend_pizzas:
    print (pizza)