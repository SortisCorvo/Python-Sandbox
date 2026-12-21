python_ = {
    'variable' : 'A variable is a name that refers to a value stored in memory.',
    'function' : 'A function is a reusable block of code that performs a specific task.',
    'loop' : 'A loop repeatedly runs a block of code until a condition is met.',
    'list' : 'A list is an ordered, mutable collection of items.',
    'dictionary' : 'A dictionary stores data as key-value pairs for fast lookup.',
}

for key, value in python_.items ():
    print (f"{key} : {value}")

print ('\n')

python_['string'] = 'A string is a sequence of characters used to represent text.'
python_['module'] = 'A module is a file containing Python code that can be imported and reused.'
python_['class'] = 'A class is a blueprint for creating objects with shared attributes and methods.'
python_['tuple'] = 'A tuple is an ordered, immutable collection of items.'
python_['boolean'] = 'A boolean is a data type that has only two possible values: True or False.'

for key, value in python_.items ():
    print (f"{key} : {value}")