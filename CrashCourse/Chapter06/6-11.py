cities = {
    'A' : {
        'country' : 'a',
        'population' : '10000',
        'fact' : 'beautiful',
    },
    'B' : {
        'country' : 'b',
        'population' : '122',
        'fact' : 'small',
    },
    'C' : {
        'country' : 'c',
        'population' : '54321',
        'fact' : 'big',
    },
}

for key, value in cities.items ():
    print (f"The {key} belong of {value['country']} has {value['population']} peoples and it is {value['fact']}")