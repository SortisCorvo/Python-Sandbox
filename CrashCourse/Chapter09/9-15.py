import random

lottery = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'A', 'B', 'C', 'D', 'E')

a = []

for i in range (4):
    a.append (random.choice (lottery))

b = []
k = True
c = 1

while k:

    b = []
    for j in range (4):
        b.append (random.choice (lottery))

    if b == a:
        k = False
        break

    c = c + 1

print (f"A total of {c} guesses were made before the number was guessed correctly.")