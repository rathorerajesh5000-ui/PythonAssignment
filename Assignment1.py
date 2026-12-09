
# Write a program that takes the length and width of a rectangular yard
# and the length and width of a rectangular house.
# The program should compute the time required to cut the grass
# at the rate of two square feet per second.

  # output = 740 

l = 20
w = 20

hl = 5
hw = 6

ya = l * w

ha = hl * hw

ga = ya - ha

time = ga * 2

print("Total time =", time, "seconds")