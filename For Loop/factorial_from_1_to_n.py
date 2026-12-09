# Q. Factorial from 1 to N

n = int(input("Enter N: "))

for i in range(1, n + 1):

    fact = 1

    for j in range(1, i + 1):
        fact = fact * j

    print(i, "! =", fact)
