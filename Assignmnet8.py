#Write a Python program that reads two integer values n1 and n2. 
# Use a while loop to calculate the sum of odd numbers between n1 and n2.

# output :-->
#Enter first integer: 1
#Enter second integer: 10
#Sum of odd numbers = 25

n1 = int(input("Enter first integer: "))
n2 = int(input("Enter second integer: "))

sum_odd = 0
i = n1

while i <= n2:
    if i % 2 != 0:
        sum_odd = sum_odd + i

    i = i + 1

print("Sum of odd numbers =", sum_odd)