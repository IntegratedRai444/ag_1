# Practical 8(b)

def power_set(nums):
    if len(nums) == 0:
        return [[]]
    small = power_set(nums[1:])
    first = nums[0]
    new = []
    for s in small:
        new.append([first] + s)
    return small + new

nums = list(map(int, input("Enter numbers: ").split()))

p = power_set(nums)

even_sets = []
for s in p:
    if sum(s) % 2 == 0:
        even_sets.append(s)

# Sort by length (larger first, smallest last)
even_sets.sort(key=len, reverse=True)

print("Even sum subsets (smallest last):")
for s in even_sets:
    print(s)
