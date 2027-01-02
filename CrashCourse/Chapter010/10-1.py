from pathlib import Path

File = Path ('learning_python.txt')

text = File.read_text (encoding = 'utf-8').rstrip ()

print (text)

line = File.read_text (encoding = 'utf-8').splitlines ()

print (line)