# Q. Write a program to count the number of digits in a given number.

n = int(input("Enter a number: "))

count = 0

for digit in str(abs(n)):
    count = count + 1

print("Total digits =", count)
