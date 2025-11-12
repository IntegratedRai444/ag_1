# Practical 7(b)

nums = list(map(int, input("Enter integers separated by space: ").split()))
target = int(input("Enter target sum: "))

print("Pairs with sum =", target, ":")
found = False

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print(f"({nums[i]}, {nums[j]})")
            found = True

if not found:
    print("No pairs found.")
