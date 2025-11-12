# Practical 7(c)

tup = tuple(map(int, input("Enter tuple elements separated by space: ").split()))
n = int(input("Enter number of positions to rotate: "))

# Left rotation
left_rotated = tup[n:] + tup[:n]

# Right rotation
right_rotated = tup[-n:] + tup[:-n]

print("Original Tuple:", tup)
print("Left Rotated Tuple:", left_rotated)
print("Right Rotated Tuple:", right_rotated)
