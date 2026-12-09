# Write a Python program using a for loop that takes a string as input
# and counts the number of spaces in the given string.
# Also print the number of spaces counted.

#output 
# 4

s = "Hello I am using Python"
count = 0

for i in s:
    if i == " ":
        count = count + 1

print("Number of spaces =", count)