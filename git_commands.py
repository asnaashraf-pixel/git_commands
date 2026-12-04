 # wap to return the length of each word from the text

text = "python is a programming language"
words = text.split()
new = {i:len(i) for i in words}
print(new)