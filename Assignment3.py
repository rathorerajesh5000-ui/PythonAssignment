# A company gives a festival discount on the purchase of products
# in the following percentages:
#
# If the purchase amount is less than ₹1000, then 5% discount.
# If the purchase amount is greater than or equal to ₹1000
# but less than or equal to ₹3000, then 10% discount.
# If the amount is greater than ₹3000 but less than ₹5000,
# then 12% discount.
# Otherwise, 15% discount.
#
# Write a Python program to compute the amount to be paid
# by customers after discount.

#output
 # Enter purchase amount: 1500
 # Discount = 150.0
 #Amount to be paid = 1350.0

Amount = int(input("Enter purchase amount: "))

if Amount < 1000:
    d = Amount * 0.05

elif Amount >= 1000 and Amount <= 3000:
    d = Amount * 0.10

elif Amount > 3000 and Amount < 5000:
    d = Amount * 0.12

else:
    d = Amount * 0.15

pay = Amount - d

print("Discount =", d)
print("Amount to be paid =", pay)