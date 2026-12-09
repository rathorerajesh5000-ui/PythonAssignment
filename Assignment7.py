# Write a Python program to find a number in a list using the break statement.


# Write a Python program to find a number in a list using the break statement.

 #  output :->
 #  Enter number: 44
 #  Element found at index 4

l1 = (10, 2, 5, 9, 44, 56, 12, 9, 22, 14, 80, 99)

k = False

a = int(input("Enter number: "))

for i in range(len(l1)):
    if a == l1[i]:
        print("Element found at index", i)
        k = True
        break

if k == False:
    print("Element not found")