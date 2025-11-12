# Practical 6: Pascal's Triangle using for loop

# Input number of rows
rows = int(input("Enter number of rows: "))

# Generate Pascal's Triangle
for i in range(rows):
    # Print leading spaces for proper alignment
    print(" " * (rows - i), end="")

    # First element in a row is always 1
    num = 1
    for j in range(i + 1):
        print(num, end=" ")
        # Calculate the next value in the row
        num = num * (i - j) // (j + 1)
    print()  # Move to next line
