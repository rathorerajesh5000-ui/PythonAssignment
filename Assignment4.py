# Write a program to calculate a telephone bill with the following
# rate structure for long-distance calls.
#
# The regular rate for a call is ₹0.40 per minute.
# Any call started after 6 PM but before 8 AM gets a 50% discount.
# Any call longer than 60 minutes receives a 15% discount.
# All calls are subject to 4% federal tax on the cost after any discount.
#
# Write a program that takes the start time and length of a call
# in minutes. The gross cost (before any discount) and net cost
# should be displayed.



#output -->
#Enter start time (0-23): 16
#Enter duration in minutes: 70.30
# 4.218


time = float(input("Enter start time (0-23): "))
d = float(input("Enter duration in minutes: "))

# Calculate gross cost
amt = d * 0.40

# Calculate discount
if time >= 18 or time < 8:
    discount = amt * 0.50

elif d > 60:
    discount = amt * 0.15

else:
    discount = 0

# Calculate cost after discount
discount = amt * 0.15
print(discount)