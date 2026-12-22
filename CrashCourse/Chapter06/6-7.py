Sortis = {
    'first_name' : 'Sortis',
    'last_name' : 'Corvo',
    'age' : '18',
    'city' : 'Valdris',
}

print (f"Hello! I'm {Sortis['first_name']} {Sortis['last_name']}! I'm {Sortis['age']} yeras old. I am from {Sortis['city']}!\n")

Anna = {
    'first_name' : 'Anna',
    'last_name' : 'G',
    'age' : '19',
    'city' : 'Berlino',
}

Isa = {
    'first_name' : 'Isa',
    'last_name' : 'Lora',
    'age' : '20',
    'city' : 'London', 
}

people = [Sortis, Anna, Isa]

for a in people:
    print (f"Hello! I'm {a['first_name']} {a['last_name']}! I'm {a['age']} yeras old. I am from {a['city']}!\n")



