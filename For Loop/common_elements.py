# Q. Find common elements in two lists

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

common = []

for num in a:

    if num in b and num not in common:
        common.append(num)

print("Common elements:", common)
