my_foods = ['pizza', 'falaferl', 'carrot cake']
friend_foods = my_foods[ : ]

my_foods.append ('BBQ chicken')
friend_foods.append ('Four cheese')

print ("My favourite foods are: ")
for food in my_foods:
    print (food)

print ("\nMy firend's favourite foods are: ")
for food in friend_foods:
    print (food)