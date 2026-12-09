#Write a Python program to take a string value and calculate and print the number of unique
# characters using a dictionary.


#output ;->
# 13
# {'T': 1, 'h': 1, 'i': 3, 's': 3, ' ': 3, 'a': 1, 't': 1, 'r': 1, 'n': 1, 'g': 1}
s = "This is a string"

d = {}

for i in s:
    if i in d.keys():
        d[i] += 1
    else:
        d[i] = 1

print(len(d))
print(d)