def make_shirt (size, word = "I love Python"):
    print (f"The size of your custom shirt is: {size} \nThe text to be printed is: {word}")

size = int (input ("Enter the size of your shirt: "))
word = input ("Enter your word: ")

if not word:
    make_shirt (size)
else:
    make_shirt (size, word)

print ("\n")
