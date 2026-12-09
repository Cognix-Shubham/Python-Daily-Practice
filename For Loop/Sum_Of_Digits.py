# Q. Find the sum of digits of a number

n = int(input("Enter a number: "))
total = 0

for digit in str(abs(n)):
    total = total + int(digit)

print("Sum of digits =", total)
