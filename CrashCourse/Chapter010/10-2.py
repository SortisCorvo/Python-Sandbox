from pathlib import Path

File =  Path ('learning_python.txt')

text = File.read_text (encoding = 'utf-8').replace ('Python', 'C').rstrip ()

print (text)