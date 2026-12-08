# Q4. Write a program to calculate the sum of numbers from 1 to N.

n = int(input("Enter a number: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)
