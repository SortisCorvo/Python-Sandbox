snack = {
    'type' : 'snack',
    'master' : 'Sortis',
}

cat = {
    'type' : 'cat',
    'master' : 'Anna',
}

dog = {
    'type' : 'dog',
    'master' : 'Isa',
}

pets = [snack, cat, dog]

for pet in pets:
    print (f"The {pet['type']} is belong of {pet['master']}.")