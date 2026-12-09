# Write a Python program to calculate the sum of all elements in a list that
# are greater than or equal to 5.


#output
#Sum = 37 

l1 = (5, 7, 14, 1, 11)
sum = 0

for i in l1:
    if i >= 5:
        sum = sum + i

print("Sum =", sum)
