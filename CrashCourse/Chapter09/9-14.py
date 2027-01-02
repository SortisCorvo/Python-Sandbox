import random

lottery = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'A', 'B', 'C', 'D', 'E')

a = []

for i in range (4):
    a.append (random.choice (lottery))

print ("As long as the lottery ticket shows ", end = "")
for s in a:
    print (s, end = "")

print (", you win the prize.")